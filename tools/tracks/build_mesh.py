"""Editor track JSON -> precisely smoothed centre line (0.02 m stations, C4 spline) -> watertight STL of the deck, STL of the
supports, textured OBJ chunks for MuJoCo, quality report.

    python build_mesh.py <track.json> <outdir> [--scale 1.0] [--ds 0.02] [--thick 0.04]

Frame: x,y,z in metres, z = floor. Bank > 0: right edge higher (left-turn banking). Lane width 1 m.
"""
import argparse, json, math, os, sys
import numpy as np
from scipy.interpolate import splprep, splev, CubicSpline
from scipy.ndimage import gaussian_filter1d
from PIL import Image

W, NX = 1.0, 25          # width, points across the top surface

def smooth_centerline(d, scale, ds, sig_xy=0.015, sig_z=0.5):
    x = np.array(d["x"]) * scale; y = np.array(d["y"]) * scale; z = np.array(d["z"]); bk = np.array(d["bank"]); N = len(x)
    seg = np.hypot(np.diff(np.r_[x, x[0]]), np.diff(np.r_[y, y[0]])); u = np.r_[0, np.cumsum(seg)]; L0 = u[-1]
    px, py = np.r_[x, x[0]], np.r_[y, y[0]]
    tck, _ = splprep([px, py], u=u, s=N * sig_xy**2, per=True, k=5)
    # arc-length reparametrisation
    uu = np.linspace(0, L0, int(L0 / 0.002) + 1); X, Y = splev(uu, tck); c = np.r_[0, np.cumsum(np.hypot(np.diff(X), np.diff(Y)))]
    L = c[-1]; n = int(round(L / ds)); s = np.arange(n) * (L / n); ds = L / n
    uq = np.interp(s, c, uu); xs, ys = splev(uq, tck); dx, dy = splev(uq, tck, der=1); ddx, ddy = splev(uq, tck, der=2)
    sp = np.hypot(dx, dy); yaw = np.arctan2(dy, dx); kap = (dx * ddy - dy * ddx) / sp**3
    # heights and bank: periodic gaussian smoothing on the original grid, then periodic cubic spline to the fine grid
    t0 = np.arange(N) / N
    zs0 = gaussian_filter1d(z, sig_z / d["ds"] / scale if False else sig_z / (L0 / N), mode="wrap")
    bs0 = gaussian_filter1d(bk, sig_z / (L0 / N), mode="wrap")
    cz = CubicSpline(np.r_[t0, 1.0], np.r_[zs0, zs0[0]], bc_type="periodic"); cb = CubicSpline(np.r_[t0, 1.0], np.r_[bs0, bs0[0]], bc_type="periodic")
    t = s / L; zz = cz(t); bank = cb(t); dzds = cz(t, 1) / L; pitch = np.arctan(dzds)
    # bank is not a lateral slope on bridges (kept zero there by the editor); also clamp
    return dict(n=n, ds=ds, L=L, s=s, x=xs, y=ys, z=zz, yaw=yaw, pitch=pitch, bank=bank, kap=kap, L0=L0, xy_orig=(x, y))

def cross_section(c, thick):
    """vertices [n, NX+2, 3]: NX top points (left -> right) then bottom-left, bottom-right."""
    n = c["n"]; w = np.linspace(W / 2, -W / 2, NX)       # +w = left
    nx_, ny_ = -np.sin(c["yaw"]), np.cos(c["yaw"]); cb, sb = np.cos(c["bank"]), np.sin(c["bank"])
    V = np.zeros((n, NX + 2, 3))
    for k, wk in enumerate(w):
        V[:, k, 0] = c["x"] + wk * nx_ * cb; V[:, k, 1] = c["y"] + wk * ny_ * cb; V[:, k, 2] = c["z"] - wk * sb
    for k, wk in ((NX, W / 2), (NX + 1, -W / 2)):
        V[:, k, 0] = c["x"] + wk * nx_ * cb; V[:, k, 1] = c["y"] + wk * ny_ * cb; V[:, k, 2] = c["z"] - wk * sb - thick
    return V

def faces_of(n):
    """triangles of the closed deck (indices into V.reshape(-1,3)), outward normals."""
    m = NX + 2; F = []
    idx = lambda i, k: (i % n) * m + k
    for i in range(n):
        for k in range(NX - 1):                      # top (normal up): left->right along k, forward along i
            a, b, c_, d = idx(i, k), idx(i, k + 1), idx(i + 1, k + 1), idx(i + 1, k)
            F += [(a, d, c_), (a, c_, b)]
        # left side (k=0 top, NX bottom-left): normal points left
        a, b, c_, d = idx(i, 0), idx(i + 1, 0), idx(i + 1, NX), idx(i, NX)
        F += [(a, c_, b), (a, d, c_)]
        # right side (k=NX-1 top, NX+1 bottom-right): normal points right
        a, b, c_, d = idx(i, NX - 1), idx(i, NX + 1), idx(i + 1, NX + 1), idx(i + 1, NX - 1)
        F += [(a, c_, b), (a, d, c_)]
        # bottom (normal down)
        a, b, c_, d = idx(i, NX), idx(i, NX + 1), idx(i + 1, NX + 1), idx(i + 1, NX)
        F += [(a, b, c_), (a, c_, d)]
    return np.array(F)[:, ::-1].copy()

def check_mesh(V, F):
    from collections import Counter
    e = Counter()
    for a, b, c in F:
        for p, q in ((a, b), (b, c), (c, a)): e[(p, q)] += 1
    badl = [(p, q) for (p, q), v in e.items() if v != 1 or e.get((q, p), 0) != 1]; bad = len(badl)
    if bad: print('bad edge kinds', Counter((p % (NX + 2), q % (NX + 2)) for p, q in badl).most_common(6))
    v0 = V[F[:, 0]]; v1 = V[F[:, 1]]; v2 = V[F[:, 2]]; vol = float(np.einsum("ij,ij->i", v0, np.cross(v1, v2)).sum() / 6)
    return bad, vol

def write_stl(path, V, F, name="track"):
    n = len(F); a = V[F[:, 0]]; b = V[F[:, 1]]; c = V[F[:, 2]]; nr = np.cross(b - a, c - a); nr /= np.maximum(np.linalg.norm(nr, axis=1, keepdims=True), 1e-12)
    rec = np.zeros(n, dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]); rec["n"] = nr; rec["v"] = np.stack([a, b, c], 1)
    with open(path, "wb") as f: f.write(name.encode().ljust(80, b" ")); f.write(np.uint32(n).tobytes()); f.write(rec.tobytes())

def supports(c, V, step=1.2, half=0.03, margin=0.04, shift_max=0.6):
    """thin square columns under raised parts: list of (cx, cy, z_top, z_bottom=0).

    A column stands at a deck edge and runs straight down to the floor, so where another part of the track passes
    underneath (crossings) it would pierce that deck. A candidate is therefore checked against every centre-line station
    that is further than 3 m away along the track and whose deck top is below the column top: if the column footprint
    (+ margin) overlaps that deck's half width, the column is moved along the track in 0.05 m steps (up to shift_max)
    to the first clear spot, and dropped if there is none."""
    from scipy.spatial import cKDTree
    out = []; n = c["n"]; k = int(step / c["ds"]); P = np.c_[c["x"], c["y"]]; T = cKDTree(P); S = c["s"]; L = c["L"]; Z = c["z"]
    R = W / 2 + half * 1.5 + margin                                   # footprint radius (centre-line distance) that counts as "on that deck"
    def blocked(cx, cy, zt, i):
        for j in T.query_ball_point([cx, cy], R):
            sep = abs(S[j] - S[i]); sep = min(sep, L - sep)
            if sep > 3.0 and Z[j] < zt: return True
        return False
    dshift = max(1, int(round(0.05 / c["ds"]))); nshift = int(round(shift_max / 0.05))
    for i in range(0, n, k):
        if c["z"][i] <= 0.12: continue
        for kk in (0, NX - 1):
            for m in [0] + [q * sg for q in range(1, nshift + 1) for sg in (1, -1)]:
                ii = (i + m * dshift) % n; p = V[ii, kk]
                if p[2] - 0.04 <= 0.05: break                          # low enough that no column is wanted here
                if not blocked(p[0], p[1], p[2] - 0.04, ii): out.append((p[0], p[1], p[2] - 0.04)); break
    return out

def box_mesh(cx, cy, zt, h=0.03):
    v = np.array([[cx + sx * h, cy + sy * h, z] for z in (0.0, zt) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    f = [(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4), (1, 2, 6), (1, 6, 5), (2, 3, 7), (2, 7, 6), (3, 0, 4), (3, 4, 7)]
    return v, np.array(f)

def make_texture(path):
    n = 512; rng = np.random.default_rng(3); img = np.full((n, n, 3), (46, 48, 53), float)
    img += rng.normal(0, 4.5, (n, n, 1)) + rng.normal(0, 1.5, (n, n, 3))
    e = int(0.035 * n)
    img[:, :e] = (232, 232, 226); img[:, n - e:] = (232, 232, 226)               # edge lines
    for k in range(0, n, n // 2): img[k:k + n // 4, n // 2 - 3:n // 2 + 3] = (200, 200, 196)  # dashed centre (0.5 m dash, 0.5 m gap per 1 m tile)
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(path)

def write_obj_chunks(out, c, V, chunk=400):
    n = c["n"]; m = NX + 2; names = []; make_texture(os.path.join(out, "deck_tex.png")); S = c["s"]
    for ci, i0 in enumerate(range(0, n, chunk)):
        i1 = min(i0 + chunk, n); rows = range(i0, i1 + 1)
        top = [V[i % n, :NX] for i in rows]; body = [V[i % n] for i in rows]
        # top: textured
        with open(os.path.join(out, f"deck_top_{ci:02d}.obj"), "w") as f:
            vi = 0; lines_v, lines_t, lines_f = [], [], []
            for r, i in enumerate(rows):
                for k in range(NX):
                    p = V[i % n, k]; lines_v.append(f"v {p[0]:.5f} {p[1]:.5f} {p[2]:.5f}")
                    sv = S[i % n] + (c["L"] if i >= n else 0.0); lines_t.append(f"vt {k / (NX - 1):.5f} {sv:.5f}")
            for r in range(len(rows) - 1):
                for k in range(NX - 1):
                    a = r * NX + k + 1; b = a + 1; cc = a + NX + 1; d = a + NX
                    lines_f += [f"f {a}/{a} {cc}/{cc} {d}/{d}", f"f {a}/{a} {b}/{b} {cc}/{cc}"]
            f.write("\n".join(lines_v + lines_t + lines_f) + "\n")
        # body (sides + bottom): untextured
        with open(os.path.join(out, f"deck_body_{ci:02d}.obj"), "w") as f:
            lv, lf = [], []
            for i in rows:
                for k in (0, NX - 1, NX, NX + 1):
                    p = V[i % n, k]; lv.append(f"v {p[0]:.5f} {p[1]:.5f} {p[2]:.5f}")
            for r in range(len(rows) - 1):
                b0 = r * 4 + 1; b1 = b0 + 4  # cols: 0 TL,1 TR,2 BL,3 BR
                q = lambda a, b, cc, d: [f"f {a} {b} {cc}", f"f {a} {cc} {d}"]
                lf += q(b0, b1, b1 + 2, b0 + 2) + q(b0 + 1, b0 + 3, b1 + 3, b1 + 1) + [f"f {b0+2} {b1+3} {b0+3}", f"f {b0+2} {b1+2} {b1+3}"]
            f.write("\n".join(lv + lf) + "\n")
        names.append(ci)
    return names

def fillet_poly(v, dx):
    """polyline [(x, z, r)] with each corner rounded by a circular arc of radius r (copy of scripts/jump/jump_terrain.py _fillet,
    which imports UR-Mujoco ur_mujoco.dynamics3d at module level)."""
    P = np.array([[a, b] for a, b, _ in v], float); R = [r for _, _, r in v]
    pts = [P[0]]
    for i in range(1, len(P) - 1):
        a, b, c = P[i - 1], P[i], P[i + 1]
        u1 = (a - b) / np.linalg.norm(a - b); u2 = (c - b) / np.linalg.norm(c - b)
        ang = np.arccos(np.clip(u1 @ u2, -1, 1))            # interior angle
        if R[i] <= 0 or ang > np.pi - 1e-3:
            pts.append(b); continue
        t = R[i] / np.tan(ang / 2)                           # distance from the corner to the tangent points
        t = min(t, 0.45 * np.linalg.norm(a - b), 0.45 * np.linalg.norm(c - b)); r = t * np.tan(ang / 2)
        p1 = b + u1 * t; p2 = b + u2 * t
        bis = (u1 + u2); bis /= np.linalg.norm(bis); cen = b + bis * (r / np.sin(ang / 2))
        a1 = np.arctan2(*(p1 - cen)[::-1]); a2 = np.arctan2(*(p2 - cen)[::-1])
        d = (a2 - a1 + np.pi) % (2 * np.pi) - np.pi
        n = max(int(abs(d) * r / dx), 3)
        for s in np.linspace(0, 1, n):
            th = a1 + d * s; pts.append(cen + r * np.array([np.cos(th), np.sin(th)]))
    pts.append(P[-1]); return np.array(pts)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("track"); ap.add_argument("out"); ap.add_argument("--scale", type=float, default=1.0)
    ap.add_argument("--ds", type=float, default=0.02); ap.add_argument("--thick", type=float, default=0.04)
    ap.add_argument("--humps", default=None, help='raised-cosine humps on the centre line: "s_centre:height:half_length,..." in m, e.g. 11:0.12:0.75,13.6:0.07:0.75')
    ap.add_argument("--rest-on-floor", action="store_true", help="after building the cross-section shift the whole track in z so the lowest slab vertex (banked low edge) sits on z=0 instead of below the floor")
    ap.add_argument("--jump", type=float, default=None, help="s [m] of the foot of a big-hill/small-hill jump added to the centerline height")
    ap.add_argument("--profile", default=None, help='polyline height bump added to the centre line: "s:dz:r;s:dz:r;..." in m (s along the track, '
                    'dz added height, r fillet radius of the corner at that vertex, 0 = sharp), outside the first/last vertex dz = 0. '
                    'For asymmetric kickers (steep take-off face with a lip) and landing ramps, e.g. 10:0:0;11.6:0:1.5;12.5:0.25:0;13:0.02:0.3;...')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True); d = json.load(open(a.track))
    c = smooth_centerline(d, a.scale, a.ds)
    if a.jump is not None:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "jump"))
        from jump_terrain import _fillet
        q = _fillet([(-3, 0, 0), (0, 0, 1.5), (2.5, 0.45, 2.2), (3.35, 0.0, 1.5), (4.7, 0.15, 1.0), (5.26, 0.0, 1.0), (8.26, 0.0, 1.5), (13, 0, 0)], 0.01)
        c["z"] = c["z"] + np.interp(c["s"] - a.jump, q[:, 0], q[:, 1], left=0.0, right=0.0)
        c["pitch"] = np.arctan(np.gradient(c["z"], c["s"]))
    if a.humps:                                    # raised-cosine humps on the centre-line height: "s_centre:height:half_length,..." (m)
        for tok in a.humps.split(","):
            sc, h, w = map(float, tok.split(":")); d = c["s"] - sc; d = (d + c["L"] / 2) % c["L"] - c["L"] / 2   # signed distance along the (closed) track
            c["z"] = c["z"] + np.where(np.abs(d) < w, h * 0.5 * (1 + np.cos(np.pi * d / w)), 0.0)
        c["pitch"] = np.arctan(np.gradient(c["z"], c["s"]))
    if a.profile:                                  # filleted polyline bump (same fillet as --jump): "s:dz:r;..." (m)
        q = fillet_poly([tuple(map(float, tok.split(":"))) for tok in a.profile.split(";")], 0.005)
        q = q[np.r_[True, np.diff(q[:, 0]) > 1e-9]]
        c["z"] = c["z"] + np.interp(c["s"], q[:, 0], q[:, 1], left=0.0, right=0.0)
        c["pitch"] = np.arctan(np.gradient(c["z"], c["s"]))
    c['z'] = c['z'] + a.thick - c['z'].min()      # slab rests on the floor
    V = cross_section(c, a.thick); n = c["n"]
    zlow = float(V[..., 2].min())
    if a.rest_on_floor and zlow != 0.0:                                  # banked parts: the low edge of the slab went below z=0 (up to 12 cm on my_track_v2)
        c["z"] = c["z"] - zlow; V = cross_section(c, a.thick); print(f"slab shifted by {-zlow:+.4f} m so its lowest point rests on z=0")
    F = faces_of(n); Vf = V.reshape(-1, 3)
    bad, vol = check_mesh(Vf, F)
    write_stl(os.path.join(a.out, "deck.stl"), Vf, F, "racecode-bench deck")
    sup = supports(c, V); SV, SF = [], []
    for k, (cx, cy, zt) in enumerate(sup):
        v, f = box_mesh(cx, cy, zt); SF.append(f + 8 * k); SV.append(v)
    if sup: write_stl(os.path.join(a.out, "supports.stl"), np.vstack(SV), np.vstack(SF), "supports")
    json.dump([list(map(float, q)) for q in sup], open(os.path.join(a.out, 'supports.json'), 'w'))
    chunks = write_obj_chunks(a.out, c, V)
    # report
    kap = c["kap"]; dk = np.gradient(kap, c["s"]); dxo, dyo = c["xy_orig"]
    from scipy.spatial import cKDTree
    P = np.c_[c["x"], c["y"]]; dev = cKDTree(P).query(np.c_[dxo, dyo])[0]
    st = max(1, int(0.1 / c["ds"])); idx = np.arange(0, n, st); T = cKDTree(P[idx]); gap = 9.9; close = 0
    for i, j in T.query_pairs(0.95):
        ii, jj = idx[i], idx[j]; sep = abs(c["s"][ii] - c["s"][jj]); sep = min(sep, c["L"] - sep)
        if sep > 3: gap = min(gap, abs(c["z"][ii] - c["z"][jj]) - a.thick)
    rep = dict(source=os.path.abspath(a.track), scale=a.scale, stations=n, ds_m=round(c["ds"], 4), length_m=round(c["L"], 2),
               max_dev_from_input_cm=round(float(dev.max()) * 100, 2), rms_dev_cm=round(float(np.sqrt((dev**2).mean())) * 100, 2),
               r_min_m=round(1 / np.abs(kap).max(), 3), max_dkappa_per_m=round(float(np.abs(dk).max()), 2),
               z_min=round(float(c["z"].min()), 3), z_max=round(float(c["z"].max()), 3), max_slope_pct=round(float(np.abs(np.tan(c["pitch"])).max() * 100), 1),
               max_bank_deg=round(float(np.degrees(np.abs(c["bank"]).max())), 1),
               min_vertical_gap_at_crossings_m=None if gap > 9 else round(float(gap), 3), supports=len(sup),
               triangles=int(len(F)), non_manifold_edges=int(bad), volume_m3=round(vol, 4), watertight=bad == 0 and vol > 0, obj_chunks=len(chunks))
    json.dump(rep, open(os.path.join(a.out, "report.json"), "w"), indent=1); print(json.dumps(rep, indent=1))
    sj = dict(ds=c["ds"], width=W, thickness=a.thick, bank_convention="bank>0: right edge higher", **{k: np.round(c[k], 5).tolist() for k in ("s", "x", "y", "z", "yaw", "pitch", "bank", "kap")})
    json.dump(sj, open(os.path.join(a.out, "centerline_smooth.json"), "w"))
if __name__ == "__main__": main()
