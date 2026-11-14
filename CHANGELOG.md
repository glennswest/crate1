# Changelog

## [Unreleased]

### 2026-11-14
- **docs:** Glue prep — strip the primer on the glue surfaces (owner
  question): sand the 13 mm butt-face bands on the side walls' inner
  faces to bare wood before glue-up; PVA doesn't bond to primer.
  Tenons/slots/mortises are machined bare and need nothing. Groove
  walls stay primed (dry-fit panels). Added to ASSEMBLY.md and the
  published guide.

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
