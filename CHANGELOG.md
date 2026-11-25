# Changelog

## [v0.24.1] — 2026-11-24

### Changed
- **perf:** cutting feed 1800 -> 2500 mm/min (chipload 0.05 ->
  0.07 per tooth at 18k/2F): real chips instead of rubbing - runs
  cooler, preserves bit edge life. Owner-approved.

## [v0.24.0] — 2026-11-23

### Changed
- **feat:** envelope-only tabs (matches crate2 v0.24.0).

## [v0.23.0] — 2026-11-23

### Changed
- **feat:** triangle snap tabs (matches crate2 v0.23.0).

## [v0.22.2] — 2026-11-23

### Fixed
- **revert:** gridfinity cell 37.8 (matches crate2 v0.22.2).

## [v0.22.1] — 2026-11-23

### Fixed
- **fix:** gridfinity cell 38.4 (matches crate2 v0.22.1).

## [v0.22.0] — 2026-11-23

### Changed
- **feat/fix:** M8/M9 dust collection + 1.3 thru overcut (matches
  crate2 v0.22.0).

## [v0.21.0] — 2026-11-23

### Added
- **feat:** gridfinity/plain output trees + stick plain/ subfolder
  (matches crate2 v0.21.0).

## [v0.20.1] — 2026-11-23

### Fixed
- **fix:** true dogbone reliefs - 0.6 corner cover (matches
  crate2 v0.20.1).

## [v0.20.0] — 2026-11-23

### Changed
- **BREAKING:** check dogs use EXISTING bed grid holes only - the
  bolted spoilboard is never cut (matches crate2 v0.20.0).

## [v0.19.0] — 2026-11-23

### Changed
- **BREAKING (sheet workflow):** one-rule fence registration both
  runs; dogs become oversize check pins in waste; rapid dog-jump
  guard. Matches crate2 v0.18.1 + v0.19.0.

## [v0.18.0] — 2026-11-23

### Changed
- **BREAKING (sheet workflow):** flip spots searched into nest
  waste, mirror axis (w+3)/2 so both fences stay in, 04 cuts
  sockets fresh each sheet; long-axis pocket raster + wall finish
  laps. Includes the 04_cut_flip_sockets writer (crate2 v0.17).
  Matches crate2 v0.18.0.

## [v0.16.1] — 2026-11-19

### Fixed
- **fix:** M4 insert bores 9.5 deep (matches crate2 v0.16.1).

## [v0.16.0] — 2026-11-19

### Added
- **feat:** outline finish skim + 0.8 thru overcut (matches crate2
  v0.16.0).

## [v0.15.1] — 2026-11-19

### Fixed
- **fix/perf:** 1.0 flip-hole overcut + inline grip finish skim
  (matches crate2 v0.15.1).

## [v0.15.0] — 2026-11-19

### Added
- **feat:** grip finish skim pass (matches crate2 v0.15.0).

## [v0.14.0] — 2026-11-19

### Changed
- **feat:** stick run-order layout (matches crate2 v0.14.0):
  00_set_xyz, 01_sheet_short_run, 02_sheet_long_run,
  03_clear_flip_slugs; per-blank files in crate1/blanks/.

## [v0.13.1] — 2026-11-19

### Fixed
- **fix:** spiral-out flip holes + `13_clear_flip_slugs.nc`
  (matches crate2 v0.13.1).

## [v0.13.0] — 2026-11-19

### Added
- **feat:** G55 crate workspace + `12_set_xyz.nc` zero programmer,
  identical to crate2 v0.13.0 (XY0 fence corner, Z0 = slat + t
  11.95 = machine −1.700; spoilboard G54 untouched). One set_xyz
  run covers both crates - same offset, same stock.

## [v0.12.0] — 2026-11-19

### Changed
- **feat:** stock thickness 13.0 -> 11.95, machine-measured on the
  same lightweight-ply batch as crate2 v0.12.0 (DRO 0.4705 in over
  spoilboard zero with the tip on the board top).

## [v0.11.1] — 2026-11-16

### Fixed
- **fix:** gridfinity socket + lattice passes serpentine their
  columns (same drill-order audit as spoilboard 09_pins) -
  bottom.nc runs monotone at 8.0 m of rapids.

## [Unreleased]

### 2026-11-15
- **docs:** link the new craterack cabinet repo (4 crate drawers
  on 3832-C18EC under a worktop; lab-friendly).

## [v0.11.0] — 2026-11-15

### Changed
- **feat:** mount grid retargeted to the chosen slide (owner:
  "quality at a modest price") — **Accuride 3832-C18EC** 18in
  full-extension soft-close. Inserts switch M6 -> **E-Z LOK
  400-M4 brass** (Accuride's fixing spec is M4; slide holes won't
  pass M6): bores d9x11 -> **d6.75 x 10.5** at the C18EC
  drawer-member holes **38.1 / 131.0 / 423.3** (setback 3.0 +
  35.1 / 128.0 / ~420.3 rear slot), z 110 = slide centerline.
  Pattern is asymmetric -> chiral pre-ops **00 side_wall_a_mount /
  01 side_wall_b_mount** replace the shared file (per-blank files
  renumbered 00-09); the sheet short run now generates its 12
  bores from each wall's own marks, so chirality and any future
  pattern change follow automatically. Verified: pre-op flip maps
  exactly onto both walls' patterns; 12/12 sheet bores match
  predicted positions. Rear hole position derives from the
  published tech sheets (US next-gen + EU 450) - verify on a test
  article before production.

## [Unreleased]

### 2026-11-15
- **docs:** owner picked ball-bearing full-extension SOFT-CLOSE
  side-mount slides as the drawer rail. Buy-first rule: the M6 grid
  won't pass slide screws (#8/4mm holes), so on arrival the mount
  pattern moves to the slide's real hole positions with brass M4
  inserts; plan recorded in CLAUDE.md.

## [v0.10.0] — 2026-11-15

### Added
- **feat:** accessory MOUNT GRID (owner: brass inserts + bolt-on
  rails): three blind d9 x 11 bores per side wall OUTER face
  (x 100/254/408, z 110, symmetric so the pattern survives mirror
  and flip) for brass M6 x 10 screw-in inserts — drawer rails,
  handles, french cleat, ganging. New Part.bore() orbit feature.
  New 00 side_wall_mount outer-face pre-op (per-blank route);
  the sheet short run gains the 12 bores mirrored about the flip
  axis. Per-blank files renumbered 00-08 (walls shift +1).
  `PARAMS["mount"]["on"] = False` deletes it all (visible on the
  show face).

### Fixed
- **fix:** TRAVEL GUARD false positive — the left-edge margin used
  8.1 where the true tool-radius margin is 3.3, so the guard fired
  on every legal nest (leftmost toolpath -13.2 vs window -15). It
  had printed unseen during the v0.8.0/v0.9.0 regenerations; the
  shipped nests were verified in-window all along.

## [v0.9.0] — 2026-11-15

### Added
- **feat:** every run now generates BOTH stock variants side by side:
  `output_primed/` (on-hand primed test panels, with skims) and
  `output_raw/` (production raw sanded lightweight ply, no skims) —
  no flag-flipping. `stick.py` syncs primed by default, `python3
  stick.py raw` syncs the production tree. The old `output/` tree is
  removed. Verified: primed tree byte-identical to v0.8.0 output;
  raw tree 10 files, zero skim plunges.

## [v0.8.0] — 2026-11-15

### Added
- **feat:** `PARAMS["primed"]` stock switch (owner: production goes
  to RAW sanded lightweight ply, stained army-green or black with
  airbrushed stencil logos; the primed panels are test articles
  only). primed=False drops every primer-skim pocket — glue bonds
  raw wood directly and the walls seat at full depth. Verified:
  primed=True output unchanged; primed=False emits all files with
  zero skims and a clean nest.

### Documentation
- **docs:** ASSEMBLY "Stock finish" section — the raw-production
  switch procedure (mic the sheet -> set t in BOTH repos) and the
  military-crate finish schedule: stain/dye, dewaxed-shellac seal
  (stops stencil wicking), airbrush stencil (CNC-cut template
  option), flat topcoat.
- **docs:** ASSEMBLY sheet route names the flip-dog options: 32 mm
  chamfered 3/4in dowel, or the printed two-step dogs in spoilboard
  `print/flip_dog.stl` (O19.2 upper section halves the panel-hole
  clearance).

## [v0.7.0] — 2026-11-14

### Changed
- **feat:** TWO-PIN flip on the bed's own dog grid (owner: "really
  want pins that we can flip on... reuse our pin positions") — the
  short run bores two 3/4in holes directly over the spoilboard
  grid's x=834.6 column holes (y 50.8 / 965.2, 914 baseline); after
  the left-right flip they land on the x=349.2 column: two dogs,
  ~0.2 registration, no new holes in the bed. Flip axis = the
  grid's own symmetry column (591.936), so the grip mirror and the
  nest are centered on it. Left fence pins stay out (panel
  overhangs); side-1 placement needs only a +-4 pencil mark.

### Fixed
- **fix:** The v0.6.0 nest exceeded the measured machine Y window
  (toolpaths to 1174 vs 1160.1 work travel) — rediscovered while
  placing the pins. Nest rearranged (walls in left columns, big
  panels around the pin lane, one flat front on top, max y 1145.7)
  and a TRAVEL GUARD added to generate.py (warns whenever a
  parameter change pushes toolpaths outside the window measured in
  spoilboard PARAMS).

## [v0.6.0] — 2026-11-14

### Added
- **feat:** TWO crates per 48x48 panel (owner: "can we get a second
  in the 48x48?") — the sheet route now nests both crates (~80%
  utilization): side walls + one front/back pair rotated 90 (new
  `rotated()` emitter), verified no toolpath overlaps, all inside
  the panel.

### Changed
- **feat:** Flip registration moved to the EXISTING spoilboard
  fence pins (owner: "reuse our pin positions, instead of random
  holes") — the short run no longer bores pin holes or spoilboard
  sockets; both runs butt the panel's bottom + left edges on the
  09_pins d8 fence, flip left-right between. Cross-side error = the
  panel's width error vs PARAMS["sheet"]["w"] (mic and set it).
  Short run is now grips-only (4, mirrored). PARAMS sheet pins
  removed; edge/gap nest params added; saw-fallback layout dropped
  from sheet_layout.svg (it draws the 2-crate nest + fence pins).

## [v0.5.0] — 2026-11-14

### Added
- **feat:** Full-sheet two-sided route (owner: "short run, long run,
  done") — `sheet_short_run.nc` (future bottom face up) bores the
  two d8 flip pins thru + 6 into the spoilboard (sockets
  self-align) and cuts the end-wall grips mirrored; flip the panel
  left-right onto the pins; `sheet_long_run.nc` cuts all features
  then all outlines on tabs. Pins are the registration (panel edges
  don't matter; pins flush or below the top). Saw-cut blanks +
  per-part files stay as the fallback. sheet_layout.svg now draws
  the parts in place with the pin positions. Stick adds
  10_sheet_short_run + 11_sheet_long_run. `PARAMS["sheet"]["pins"]`.

## [v0.4.0] — 2026-11-14

### Added
- **feat:** 48x48 sheet layout — generate.py now also emits
  `output/sheet_layout.svg`, the saw diagram cutting one 1219 sq
  panel into all six blanks (left column lid + bottom, rip at 358,
  right piece crosscut into the wall strips; blanks = part + 8/side,
  kerf 3; uses 884 x 1022). `PARAMS["sheet"]`.

### Documentation
- **docs:** Sheet layout sections in README/ASSEMBLY; noted the
  workflow is one-sided except the two end-wall grip flips.

## [v0.3.0] — 2026-11-14

### Added
- **feat:** Primer skims cut by the bit (owner: "take it off with the
  bit", no sanding) — 0.3-deep, 13.5-wide pockets on the side walls'
  inner faces strip the butt-face glue bands to bare wood; PVA
  doesn't bond to primer. Tenons/slots/mortises are machined bare
  already. Side effect: end walls seat 0.3 deeper, tenon ends up to
  0.3 proud outside (flush-sand covers it); clamp corners flush on
  the outer faces. `PARAMS["skim"]`.
- **feat:** Gridfinity floor — 7×11 blind socket grid (42 pitch) in
  the bottom panel's inside face: 37.8 sq × 2.8 pockets capture each
  bin foot's straight band (full-profile 41.5 sockets would leave
  0.5 webs that crumble; this leaves 4.2), one blind relief bore per
  lattice junction clears the foot corners (junction-to-corner 2.97
  < bit r 3.175). No through cuts — the floor stays a pest seal.
  Cut the bottom INSIDE face up. `PARAMS["gridfinity"]` (switchable).

### Documentation
- **docs:** Glue prep + Gridfinity floor sections in ASSEMBLY.md and
  the published guide (interim sanding advice replaced the same day
  by the machine skims).

## [v0.2.0] — 2026-11-14

### Changed
- **feat:** NO through windows (owner: insects and rodents) — the
  hand slots became BLIND 100×30×7 grip pockets on the OUTER faces
  of the end walls, cut by new `front_wall_grip` / `back_wall_grip`
  pre-op files (outer face up, flip the blank left-right for the
  wall file; a grip tolerates a few mm of registration error). The
  lid finger pull became a blind 60×25×7 scoop in the top face (no
  flip). The assembled crate has no open penetrations: the through tenon
  slots and screw bores are filled at assembly. Stick
  renumbered 00–07 with the grip pre-ops in cut order.

## [v0.1.0] — 2026-11-14

### Added
- **feat:** initial generator — stackable 14 × 20 in (outside)
  crate from 13 mm primed panels: slide-in lid in open-front side
  grooves over a short front wall, stacking feet/notches with the
  notch floor above the lid groove (lid captured under a stacked
  crate, pitch 150.5), bottom panel in stopped grooves, hand slots,
  finger pull. Corners = Kreg EDGE loose tenons: THROUGH slots in
  the side walls (tenon ends flush outside), engraved tick lines
  for the hand-plunged edge mortises, lock screws between tenons.
  Side walls emitted as a mirrored chiral pair. MASSO .nc with safe
  start, snap-out tabs, machine park; stick.py → /MASSO/crate1/
  numbered in cut order. Pre-flighted: all 6 files, Z −13.2, safe
  start + end park verified.

## [Unreleased]

### 2026-11-14
- **docs:** docs/ASSEMBLY.md - cut order, tenon joinery, assembly
  sequence, stacking
