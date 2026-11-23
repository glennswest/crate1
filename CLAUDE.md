# crate1 — Stackable Slide-Lid Crate (Kreg loose-tenon variant)

Stackable crate from the owner's existing 13 mm primed panels:
14 × 20 in OUTSIDE footprint, 108 mm (4.25 in) usable inside,
slide-in lid, positive stacking registration. Corner joinery =
**Kreg EDGE loose tenons** (the owner: "Dont you want to try the new
tool") — the CNC half of thetable's rail→wall joint, proven here on
cheap stock. Sibling repo **crate2** is the identical crate with CNC
box-finger corners instead; cut both, compare.

## Version
- Current: **0.20.0**
- Version locations: this file, `CHANGELOG.md`, `generate.py` (`VERSION`)

## Owner constraints
- Existing primed panels, measured 13.0 mm actual ("+/- 1/2 inch").
- 14 × 20 width/depth taken as OUTSIDE; 4.25 in is usable inside
  height. If 14 × 20 was meant INSIDE, set PARAMS crate w/d to
  (inside + 26) and regenerate.
- Machine conventions from thetable/spoilboard: SAFE START (G53 Z0 →
  XY → Z), end park G53 X610 Y30 at full height, G54 XY0 = blank
  lower-left, Z0 = stock top, single ∅6.35 end mill, snap-out tabs,
  brad-nail hold-down in waste ≥15 mm off the cut lines.
- GitHub: private repo glennswest/crate1.

## Design (PARAMS in generate.py)
- Heights (crate Z): feet 0–8, bottom groove 12–25.5 (panel top 25),
  lid underside 133, lid groove 133–146.5, wall top 158.5, stacking
  notch floor 150.5 (4 above the lid groove → lid stays captured
  under a stacked crate). Stack pitch 150.5.
- Front wall is SHORT (top = 133 = lid groove bottom): the lid
  slides in over it and the optional retention screw lands in it.
- Side walls are a CHIRAL PAIR (grooves on the inner face, lid
  groove exits the front): side_wall_b is a mirrored program, both
  cut inner-face-up. Never cut A twice.
- Tenons: 8 × 22 Kreg loose tenons, 3 per corner (12 total), slots
  8.2 × 22.2 THROUGH the side walls, centered on the end wall
  thickness (6.5 off the wall end → 2.4 mm outer shoulder). Heights
  front 40/75/109.9, rear 40/88.5/136.9 (clear of both grooves and
  the top notches). Engraved ticks on the end wall inner faces mark
  the Kreg edge plunges; mortise depth = tenon len − 13 (trim 38s to
  fit the tool's max plunge if needed). 2 lock screws per corner
  between tenons (d6 clearance thru the side wall, GRK #8 into the
  end wall edge).
- SEALED (v0.2.0, insects/rodents): hand grips are BLIND 100×30×7
  pockets on the OUTER end-wall faces via _grip pre-op files (flip
  the blank, few-mm registration tolerance); lid pull is a blind
  60×25×7 top-face scoop. No open penetrations when assembled.
- Bottom groove stopped in the side walls, open-ended in the end
  walls (exits hide inside the butt joints).
- PRIMER SKIMS (v0.3.0, owner: no sanding): PVA won't bond to
  primer, so the side-wall files skim the butt-face glue bands
  (0.3 deep × 13.5 wide, inner faces, both ends) to bare wood.
  End walls seat 0.3 deeper → tenon ends up to 0.3 proud outside;
  clamp corners flush OUTSIDE, flush-sand covers the rest. Groove
  walls stay primed (dry-fit panels ride nicer on primer).
- GRIDFINITY floor (v0.3.0): 7×11 blind sockets, 42 pitch, 37.8 sq
  × 2.8 (captures the bin foot's straight 37.2 band below its top
  chamfer; full-profile sockets would leave 0.5 webs), one blind
  relief bore per lattice junction (junction→corner 2.97 < r 3.175).
  Bottom cuts INSIDE FACE UP now. PARAMS["gridfinity"].

## Stick
`stick.py` → `/Volumes/MASSO/crate1/` numbered in cut order:
00 side_wall_a, 01 side_wall_b, 02 front_wall_grip,
03 front_wall, 04 back_wall_grip, 05 back_wall, 06 bottom, 07 lid, 10 sheet_short_run, 11 sheet_long_run. Kills `._*` + dot_clean after copy.

## Work plan
- [x] v0.1.0 generator: 6 parts, pre-flighted (extents in reach,
  Z −13.2 thru, safe start + park verified on every file)
- [ ] Owner: mic a panel — if not 13.0, set PARAMS t, regenerate
- [ ] Owner: confirm the Kreg EDGE max plunge ≥ 25 (for flush 38
  tenons) or plan to trim tenons to plunge + 13
- [ ] Cut, assemble dry (tenons + lock screws), compare with crate2

## Drawer slides (RESOLVED v0.11.0, owner 2026-11-15)
Slide = **Accuride 3832-C18EC** (18in full-ext soft-close, 100lb,
M4 fixing). Mount grid retargeted from its published tech sheet:
inserts E-Z LOK 400-M4 brass, bores d6.75 x 10.5 at xs 38.1 /
131.0 / 423.3, z 110; chiral pre-ops 00/01. REMAINING owner steps:
buy slides + 400-M4 inserts; TEST-ARTICLE check = hold the real
drawer member on a cut wall, confirm all three holes (rear is
slotted, ~1mm slack) and insert grip in the ply (epoxy-set if it
strips); rack bay 382.6. Superseded plan below kept for history:
- 450 mm (18in) length (crate side is 508), 45 mm profile, 100 lb
  class, 12.7 mm per side clearance. One pair per drawer-crate.
- Slide holes take #8 / ~4 mm screws -> the M6 grid will NOT pass
  them. On arrival: measure the drawer-member hole positions (x from
  the slide front, slot centers) -> set PARAMS["mount"]["xs"]/"z" to
  the real holes and switch the inserts to brass M4 (smaller bore d
  - update mount.d after checking the insert's drill spec).
- Slide front sets back ~3 from the crate front; mount line must be
  straight (it is - one z).
- Rack bay = crate W 355.6 + 2 x 12.7 + play = ~382 opening; rack
  generator (craterack) to be built once slides are in hand.
