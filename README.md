<!-- ur-header:start -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/unicorn-racing/.github/main/profile/assets/logo-dark.png">
    <img src="https://raw.githubusercontent.com/unicorn-racing/.github/main/profile/assets/logo-light.png" alt="UNICORN Racing" width="150">
  </picture>
</p>

<h1 align="center">ur-sim-assets</h1>

<p align="center"><b>The car, its sensors and the lab hall as USD, for UR-Isaac</b></p>

<p align="center">
  <img alt="license: MIT" src="https://img.shields.io/badge/license-MIT-2ED47A?style=flat-square">
  <img alt="format: USD · UsdPreviewSurface" src="https://img.shields.io/badge/format-USD%20·%20UsdPreviewSurface-6E8BFF?style=flat-square">
  <img alt="size: 61 MB · 15.5 MB packed" src="https://img.shields.io/badge/size-61%20MB%20·%2015.5%20MB%20packed-9FB0D6?style=flat-square">
  <img alt="version: 0.1.1-beta" src="https://img.shields.io/badge/version-0.1.1--beta-6E8BFF?style=flat-square">
</p>

<p align="center"><b>English</b> · <a href="README.ko.md">한국어</a></p>

<p align="center"><sub><a href="https://github.com/unicorn-racing/racestack">racestack</a> · <a href="https://github.com/unicorn-racing/pitwall">pitwall</a> · <a href="https://github.com/unicorn-racing/lidar2d-slam">lidar2d-slam</a> · <a href="https://github.com/unicorn-racing/ur-isaac">ur-isaac</a> · <b>ur-sim-assets</b> · <a href="https://github.com/unicorn-racing/sim2real">sim2real</a> · <a href="https://github.com/unicorn-racing/docs">docs</a></sub></p>

<p align="center"><a href="https://unicorn-racing.github.io/posts/simulator-cars-en/"><img src="docs/img/car_select.gif" alt="car select screen: the seven UNICORN cars turn on a stage one after another" width="100%"></a><br><sub>Click to pick a car on our blog</sub></p>

<table>
<tr>
<td width="33%" valign="top" align="center">
<a href="https://unicorn-racing.github.io/posts/simulator-cars-en/"><img src="docs/img/cars/srx8_gte.gif" alt="the SRX8 GTE car turning on a stage"></a><br>
<b>🚗 Vehicles</b><br>
1/10 race cars, with chassis, tire material, Mid-360, camera, NUC and detection box as separate USD files.
</td>
<td width="33%" valign="top" align="center">
<img src="docs/img/tracks_overview.gif" alt="3D tracks with crossings and humps"><br>
<b>🏁 Tracks</b><br>
3D track meshes with crossings and humps, plus the lab hall (walls, floor, curtains, baked textures).
</td>
<td width="33%" valign="top">
<b>🛠️ Tools</b><br>
<code>tools/tracks</code> track mesh builder<br>
<code>tools/room_i104</code> I104 room builder<br>
<code>tools/carbon</code> carbon plate and parts<br>
<code>tools/people</code> avatars<br>
<code>tools/make_mid360_pattern.py</code> Mid-360 scan pattern<br><br>
<code>ur-isaac fetch-assets</code> fetches, checks and unpacks one release archive.
</td>
</tr>
</table>

<!-- ur-header:end -->

## Vehicles

<table>
<tr>
<td width="25%" align="center" valign="top"><a href="https://unicorn-racing.github.io/posts/simulator-cars-en/#srx8-gte-r"><img src="docs/img/cars/srx8_gte_r.gif" alt="SRX8 GTE-R turning on a stage" width="100%"></a><br><b>SRX8 GTE-R</b><br><sub>✅ drives in <a href="https://github.com/unicorn-racing/ur-mujoco/tree/main/srx8">UR-MuJoCo</a></sub></td>
<td width="25%" align="center" valign="top"><a href="https://unicorn-racing.github.io/posts/simulator-cars-en/#slash-carbon"><img src="docs/img/cars/slash_carbon.gif" alt="Slash carbon turning on a stage" width="100%"></a><br><b>Slash carbon</b><br><sub>✅ drives in <a href="https://github.com/unicorn-racing/ur-isaac">UR-Isaac</a></sub></td>
<td width="25%" align="center" valign="top"><a href="https://unicorn-racing.github.io/posts/simulator-cars-en/#srx8-gte"><img src="docs/img/cars/srx8_gte.gif" alt="SRX8 GTE turning on a stage" width="100%"></a><br><b>SRX8 GTE</b><br><sub>3D model only</sub></td>
<td width="25%" align="center" valign="top"><a href="https://unicorn-racing.github.io/posts/simulator-cars-en/#slash-4x4"><img src="docs/img/cars/slash.gif" alt="Slash 4x4 turning on a stage" width="100%"></a><br><b>Slash 4x4</b><br><sub>3D model only</sub></td>
</tr>
<tr>
<td width="25%" align="center" valign="top"><a href="https://unicorn-racing.github.io/posts/simulator-cars-en/#fiesta"><img src="docs/img/cars/fiesta.gif" alt="Fiesta turning on a stage" width="100%"></a><br><b>Fiesta</b><br><sub>3D model only</sub></td>
<td width="25%" align="center" valign="top"><a href="https://unicorn-racing.github.io/posts/simulator-cars-en/#hama"><img src="docs/img/cars/hama.gif" alt="HAMA turning on a stage" width="100%"></a><br><b>HAMA</b><br><sub>3D model only</sub></td>
<td width="25%" align="center" valign="top"><a href="https://unicorn-racing.github.io/posts/simulator-cars-en/#f1"><img src="docs/img/cars/f1.gif" alt="F1 turning on a stage" width="100%"></a><br><b>F1</b><br><sub>3D model only</sub></td>
<td width="25%" align="center" valign="middle"><a href="https://unicorn-racing.github.io/posts/simulator-cars-en/"><b>Pick a car on the blog →</b></a></td>
</tr>
</table>

| Car | Where its files are |
|---|---|
| SRX8 GTE-R | [`ur-mujoco/srx8/assets`](https://github.com/unicorn-racing/ur-mujoco/tree/main/srx8/assets) (a lighter mesh, for CPU and GPU simulation) |
| Slash carbon | here, `car/chassis/carbon/` (an earlier mesh of the same car; the picture shows the newer model) |
| SRX8 GTE | not published yet; its first version, `UNICORN_5`, is here (`car/vehicles/UNICORN/UNICORN_5.usd`) and drives in UR-Isaac |
| Slash 4x4, Fiesta, HAMA, F1 | not published yet, pictures only |

The five RoboRacer cars are shown with the detection box (`car/devices/detection_box/`), centred over the rear axle. The box is added for the pictures; the car files do not contain it yet.
Sizes are not to scale between cars. Some parts are estimated from photos.


This repository holds the large files (not code) that `sim` (the simulator repository of the unicorn-racing organization) uses. Version 0.1.1-beta.

| Folder | Contents | Size |
|---|---|---|
| `car/vehicles/UNICORN/UNICORN_5.usd` | Car assembly USD: chassis + Mid-360 + camera + NUC (references the files below by relative path) | 4 KB |
| `car/chassis/SRX/SRC_dw.usd`, `SRC_simple.usd` | Chassis (double wishbone, light slider chassis) | 11 MB, 1.9 MB |
| `car/materials/tire_compliant.usd` | Tire physics material | 1 KB |
| `car/devices/{cam,mid360,nuc}/*.usd` | Camera, Mid-360 and NUC exteriors (manufacturers' public CAD, `NOTICE.md`) | 15 MB |
| `car/devices/detection_box/` | RoboRacer detection box (130 × 126.5 × 205 mm, team logo; ours, MIT). Not referenced by `UNICORN_5.usd` yet | 0.6 MB |
| `car/devices/mid360/patterns/mid360-real-centr.csv` | Mid-360 scan pattern (Livox, MIT; `LICENSE.livox`, `tools/make_mid360_pattern.py`) | 25 MB |
| `hall_v2/hall_v2_flat.usda` | Digital twin v2 of the lab hall (Z up, metres, UsdPreviewSurface, curtains closed). Coordinates are in the hall floor frame F (z = 0 is the floor) | 2.2 MB |
| `hall_v2/textures/` | Wall, floor, curtain, ceiling and screen textures (planar patches taken from video + hand-made patterns) | 4.6 MB (objects included) |
| `hall_v2/assets/<object>/` | Door, whiteboard, round table, fire extinguisher, lights, screen case, stage steps: USD + textures + triangles for ray casting (`*_tris.npz`) | |
| `hall_v2/hall_v2_flat_raycast.npz` | Triangles and part names of the hall mesh (used on the CPU to check track layouts) | 0.2 MB |
| `hall_v2/hall_v2_layout.json` | Hall dimensions and object placement (the track layout tool reads the room frame from it) | 0.4 MB |
| `room_i104/room_i104_flat.usda` | Twin of lab room I104 (12.6 × 29.1 m, L-shaped, ceiling 4.54 m): walls, floor and pillars from a lidar map, floor texture from bag camera frames, furniture as simple per-kind models | |
| `room_i104/room_i104_spec.json`, `room_i104_objects.json` | Room walls, pillars and doors; object list (kind, centre, size, duct centre lines) | |
| `tracks/my_track_v2/` | 3D test track (1 m wide elevated deck, 6 crossings, banks, 128 m, 0.16 to 1.05 m high): OBJ/STL meshes, 3D centre line (`centerline_smooth.json`: x, y, z, yaw, pitch, bank), `track.json` (units, frame, stats, build commands), editor source, preview. `variants/humps_1m/` = the two-hump straight (1.0 m and 0.5 m). Built by `tools/tracks/build_mesh.py`. For MuJoCo-type simulators: a height image cannot hold the crossings | 40 MB |
| `car/chassis/carbon/` | Carbon-plate car (articulated, 11 bodies; meshes and textures from our part photos) | 8.6 MB |

In total about 70 MB (about 130 asset files; 0.1.1-beta before room_i104 and the carbon car was 61 MB, 84 files, release archive `tar.zst` 15.5 MB). The files are kept in plain git, without git LFS.

The car's settings (dimensions, actuators, sensor mounts) are in `sim` under `ur_isaac/vehicles/`, and `ur_isaac.paths.car_usd()` finds the USD in this bundle.
The duct track mesh is generated by code (`sim`'s `ur_isaac/worlds/duct/`), and the two duct fabric patterns live with that code.

## 3D tracks

`tracks/my_track_v2/`: a closed, 1 m wide elevated test track (128 m, six places where one part of the track passes over another, banked turns, 0.16 to 1.05 m above the floor). It is a mesh, not a height image: one height per (x, y) cannot describe the crossings.

<p align="center"><img src="docs/img/tracks_my_track_v2_preview.png" alt="my_track_v2 top view coloured by height, and height profile of the base track and the humps_1m variant" width="85%"></p>

**What happens when cars drive it** (the UR-Mujoco racing environment, 8 simulated 1:10 cars, pure pursuit on the centre line, one set of assumed suspension values; preliminary):

<p align="center"><img src="docs/img/tracks_overview.gif" alt="top view: eight cars drive the base track at 3 m/s and pass over and under each other" width="60%"></p>

*Base track, 3 m/s: all eight cars follow the centre line, up the slopes and over the crossings.*

`tracks/my_track_v2/variants/humps_1m/` adds two raised-cosine humps on the long straight (1.0 m and 0.5 m high). At low speed a car stays on the surface; at 6 m/s it leaves the crest and lands:

<p align="center"><img src="docs/img/tracks_humps_jump.gif" alt="chase view: a car at 6 m/s leaves the crest of the humps (air time label), lands and drives on" width="60%"></p>

*humps_1m at 6 m/s: the labels show the height above the surface while airborne and the peak after landing. Values depend on the car and suspension model.*

Files: meshes in `mesh/` (OBJ chunks for the road top and sides, supports, one 17 MB STL of the deck), `centerline_smooth.json` (x, y, z, yaw, pitch, bank, curvature every 2 cm), `track.json` (units, frame, statistics, how to rebuild), `track_source.json` (editor control points). Rebuild with `tools/tracks/build_mesh.py` (the commands are in `track.json`). The placement of the track in the hall is an assumption, see `track.json`.

## Install and use

The tools here that import the simulator (`tools/people/`, `tools/room_i104/`, `tools/carbon/`) need UR-Isaac (repository `ur-isaac`, formerly `sim`) **0.2.0 or later** (`import ur_isaac`).

### With an agent

Paste this into a coding agent (Claude Code, Codex, Gemini CLI, ...):

```text
Clone https://github.com/unicorn-racing/ur-sim-assets and read README.md.
Fetch the assets onto this machine following "Install and use → By hand"
(ur-isaac fetch-assets, which is sim/scripts/fetch_assets.sh).
Then confirm that the archive checksum and the check of every file passed,
and tell me where the assets were unpacked.
If you do not know where the release archive is, ask me.
```

The agent runs `ur-isaac fetch-assets` with the folder that holds the release archive.
Check that it reports the archive checksum and the per-file check as passed,
and that the files are in `~/.local/share/ur-isaac/assets` (or `UR_ISAAC_ASSETS`; before UR-Isaac 0.2: `~/.local/share/racing-sim/assets`, `RACING_SIM_ASSETS`).

### By hand

Users do not get this repository itself; they get a single release archive.

```bash
ur-isaac fetch-assets <folder with the archive, or host:folder>     # = sim/scripts/fetch_assets.sh
```

It copies `sim-assets-0.1.1-beta.tar.zst` and `.sha256`, checks the archive's checksum, unpacks it into `~/.local/share/ur-isaac/assets`
(or `UR_ISAAC_ASSETS`), and checks every file against the checksum list inside the archive.

## Building the archive (maintainers)

```bash
./make_archive.sh dist                         # dist/sim-assets-<VERSION>.tar.zst + .sha256 (from HEAD; adds the checksum list)
```

## Sources

Per-file sources are in `PROVENANCE.md`; terms for third-party files are in `NOTICE.md`.

- Car: the assembly, chassis and tire material USDs were made by the lab (there is no record of how the chassis was made, so `PROVENANCE.md` lists it as "unknown"). The camera, Mid-360 and NUC
  exteriors are manufacturers' public CAD. The Mid-360 scan pattern is Livox's MIT data.
- Hall v2: hall v1 was built in Blender from the 2026-11-11 lidar map; object positions, sizes and colours taken from hall video shot on 2026-11-23 were added to it.
  People and desks are not included. The code that made it is `sim2real`'s `blender/b2_hall_v2.py`, `blender/hall_v2_assets.py` and
  `scripts/scene/hall_v2_layout.py`. The Blender source (`.blend`) is not included.
- Lab-internal paths in the `source` entries of `hall_v2_layout.json` were replaced with `<lab-internal>/<file name>`.

License: MIT (`LICENSE`); third-party files: `NOTICE.md`.
