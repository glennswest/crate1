# crate1 — Assembly & Joinery (Kreg loose-tenon variant)

Drawings: `output_primed/*.svg` or `output_raw/*.svg` — primed =
test articles (with skims), raw = production sanded lightweight ply
(no skims); stick.py syncs primed by default, `stick.py raw` for
production. (colors: black = through cut, blue =
pocket/groove, magenta = through window/bore, orange = screw dimple,
green = engraved line, grey dashed = reference mark).

## Cut order (stick: /Volumes/MASSO/crate1/)
10 sheet_short_run + 11 sheet_long_run = the full-sheet route
(see Sheet routes below). Per-blank files:
00 side_wall_a_mount (blank A) → 01 side_wall_b_mount (blank B —
CHIRAL, don't swap) → 02 side_wall_a → 03 side_wall_b →
04 front_wall_grip → 05 front_wall → 06 back_wall_grip →
07 back_wall → 08 bottom → 09 lid. side_wall_mount and the *_grip files are OUTER-FACE-UP
pre-ops: run the outer-face features (insert bores / grip
pocket) on the blank's outer face first, flip the blank left-right
(same bottom edge down), then run the wall file. A grip tolerates a
few mm of registration error — no pins needed. Blanks cut inner-face-up; XY0 = blank lower-left,
Z0 = stock top. Brad-nail the margins ≥15 mm off every cut line —
the lid groove toolpath runs 8 mm PAST the front edge of the
side-wall blanks, keep that lane clear too.

**The side walls are a chiral pair.** A and B are mirrored programs
(grooves live on the inner face; the lid groove exits the front).
Cut one of each, never A twice.

## Sheet route (one 48 x 48 panel = TWO crates, no sawing)
`output_*/sheet_layout.svg` is the map. Registration is a TWO-PIN
flip on the bed's own dog grid — no new holes in the spoilboard:

1. Pull the three LEFT fence pins (the panel overhangs their line
   on both runs). Panel future BOTTOM face up: bottom edge on the
   bottom fence pins, left edge ~17 mm (±4) past the left pin line
   (pencil mark — side-1 placement is only coverage, not accuracy).
2. Run `10_sheet_short_run`: bores two 3/4in flip holes directly
   over the x=834.6 dog column's holes (y 50.8 and 965.2 — a 914 mm
   baseline) and cuts the four end-wall grips mirrored about the
   grid's symmetry axis (x=591.9).
3. Flip the panel LEFT-RIGHT, same bottom edge down. The holes land
   on the LEFT dog column (x=349.2, same heights): drop a 3/4in dog
   in each. Dog stick-up above the slat must be <= 18 (panel 13 +
   safe-Z margin 5). Registration ~0.2 mm end to end. Dogs: 32 mm
   lengths of hardwood dowel (chamfer the tops), or better, print
   the two-step dogs in spoilboard `print/flip_dog.stl` — their
   Ø19.2 upper section halves the panel-hole clearance.
4. Brad the waste zones, run `11_sheet_long_run`: every feature for
   both crates, then every outline on snap-out tabs. Done.

The nest: side walls rotated in two left columns, both back walls +
one front rotated in a third column, lids + bottoms in two big
columns around the pin lane, the last front wall flat on top. The
layout respects the measured machine window (x<=1201.8, y<=1160.1
work coords) — a TRAVEL GUARD in generate.py warns if a parameter
change pushes the nest outside it. Per-part files 00-07 remain for
re-cuts of a single part on an offcut.

## Joinery: Kreg EDGE loose tenons
The end walls butt BETWEEN the side walls. Per corner, 3 tenons
(8 × 22) + 2 lock screws:

- **CNC side**: 8.2 × 22.2 slots go THROUGH the side walls — 13 mm
  stock can't hide a face mortise, so the tenon end shows flush on
  the outside (paint it, or call it a detail). Slot centers sit 6.5
  off the wall end = the middle of the end-wall edge.
- **Kreg side**: engraved ticks on each end wall's inner face mark
  the mortise centerlines. Register the EDGE on the inner face and
  plunge the end edges at the ticks. **Mortise depth = tenon length
  − 13.** If the tool won't plunge 25 for a stock 38 tenon, trim the
  tenons to (max plunge + 13).
- **Lock screws**: d6 clearances through the side walls between the
  tenons; GRK #8 into the end-wall edge. Dry-build rule: tenons
  align, screws lock, glue makes it permanent.

## Stock finish — primed test articles, raw production (v0.8.0)
The test articles cut from the on-hand PRIMED panels; everything in
the "Glue prep" section below applies to them. The production run is
**raw sanded lightweight ply** — set `PARAMS["primed"] = False` and
regenerate: every skim disappears (glue bonds raw wood directly) and
the walls seat at full depth, no proud-tenon allowance. Mic the new
sheet and set `PARAMS["t"]` in BOTH crate repos before cutting.

Production finish schedule (military-crate look):
1. Machine and assemble raw (glue needs no prep on raw wood).
2. Stain or dye the assembled crate — army-green (olive-drab water
   dye, or thinned milk paint so the grain shows) or black (ebony
   stain / India-ink wash). Water-based keeps the weight down and
   dries fast on thin ply.
3. **Seal coat** — one light pass of dewaxed shellac. Stain alone
   doesn't seal; without this the stencil paint wicks along the
   grain and every logo edge fuzzes.
4. Stencil the logos: airbrush at 15–25 psi, white/ivory, several
   dust coats, template held flat with repositionable adhesive. The
   CNC can cut the template from 3 mm hardboard (∅6.35 bit → ≥6.5 mm
   strokes, 3.2 mm inside radii, bridges on enclosed letters).
5. Flat/matte topcoat over everything.

## Glue prep — the machine strips the primer (primed test stock only)
PVA doesn't bond to primer; a glued joint on primed stock is only as
strong as the primer's grip on the panel. The tenons, slots and Kreg
mortises are all freshly machined bare wood. The one primed glue
surface is the **butt face** — end-wall edge against side-wall inner
face — and the side-wall files now **skim it off with the bit**: a
0.3-deep, 13.5-wide primer-skim pocket at each end of both side
walls' inner faces. No sanding. Two consequences to know about:
- The end walls seat 0.3 deeper into the skims, so the tenon ends
  can sit up to 0.3 proud outside — the flush-sand step already
  covers it. Clamp the corners flush on the OUTER faces.
- Groove walls stay primed on purpose (the lid and bottom float dry;
  primer is the better bearing surface), and everything outside the
  skims keeps its primer as the finish coat.

## Gridfinity floor (v0.3.0)
The bottom panel's INSIDE face carries a **7 × 11 Gridfinity socket
grid** (42 mm pitch): blind 37.8 sq × 2.8 pockets that capture each
bin foot's straight band below its top chamfer, with one blind
relief bore at every lattice junction for the foot corners. Nothing
goes through — the floor stays a pest seal. Webs are 4.2 mm; any
multi-cell bin fits (feet are per-cell). Cut the bottom blank
**inside face up**. Set `PARAMS["gridfinity"]["on"] = False` for a
plain floor.

## Accessory mount grid (v0.11.0) — Accuride 3832-C18EC
The chosen rail is the **Accuride 3832-C18EC**: 18in (450)
full-extension ball-bearing side-mount with Easy-Close soft close,
100 lb/pair, handed-lever front disconnect — the kitchen-cabinet
slide. Accuride's fixing spec is **M4 screws** (head <= d9.6 x
2.5), so each side wall's OUTER face carries three blind
**d6.75 x 10.5** bores for **E-Z LOK 400-M4 brass knife-thread
inserts** (9.5 long, 17/64 drill, 2.5 web to the inner face).

Insert positions = slide setback 3.0 + the C18EC drawer-member
holes: x **38.1 / 131.0 / 423.3**, z **110** (slide centerline;
the 45.7 profile spans 87.2–132.8 on the flat outer band). The
rear position (423.3) sits in a slotted hole with ~1 mm slack —
**VERIFY all three against the real slide on a TEST ARTICLE wall
before cutting production.** The cam adjuster goes unscrewed (CNC
placement replaces its +-1.6 vertical adjustment). Knife-thread
brass is spec'd for hardwood: test grip in the lightweight ply —
if it strips, epoxy-set the inserts.

Crate-as-drawer numbers: construct opening = crate W + 27.0
(Accuride: drawer 1-1/16 less than opening) -> rack bay ~382.6
wide; slide front 3.0 back from the crate front; the front
disconnect levers let a crate lift out and go back to stacking
duty. Inserts also take handles / french cleat / ganging screws
(M4 pan or button heads; park screws in empty inserts).

Other uses of the same pattern: bolt-on handles, a french cleat for
wall-hanging, ganging two crates side by side. Park black screws in empty inserts — reads as transit-case hardware on the
stained crates. The bores ARE visible on the show face: set
`PARAMS["mount"]["on"] = False` for clean-sided crates. The pattern
is symmetric about the wall center, so it survives the a/b mirror
and the sheet flip.

Cutting: the pattern is ASYMMETRIC, so the pre-ops are CHIRAL —
**00 side_wall_a_mount** on blank A, **01 side_wall_b_mount** on
blank B (do not swap), each OUTER FACE UP, then flip left-right
(same bottom edge down) and run the wall file. On the sheet route
the 12 bores join the short run automatically, chirality included
(they're generated from each wall's own marks).

## Assembly sequence
1. Dry-fit everything first — no glue. Check the skim strips are
   through the primer (touch up with a card scrape if a low spot
   kept paint).
2. Lay side_wall_a inner-face-up. Glue + insert tenons into the
   front and back wall edge mortises, drop the walls onto A's slots
   (tenons pass through; tap flush from outside).
3. Slide the **bottom panel** into the three grooves NOW — it floats,
   no glue. It cannot go in after the second side wall.
4. Glue the remaining tenons, cap with side_wall_b. Clamp across
   both directions, check diagonals, drive the 8 lock screws.
5. Sand the tenon ends flush on the outer faces.
6. Slide the lid in from the front: it rides the side grooves over
   the front wall's top edge. The blind finger-pull scoop slides it out; one
   optional screw through the lid dimple into the front wall top
   edge locks it for transport.

## Stacking
Feet (2 per side wall) drop into the top-edge notches of the crate
below — positive X/Y registration, pitch 150.5 mm, works rotated
180°. The notch floor sits 4 mm above the lid groove, so a stacked
crate holds the lid captured.

## Sealed against pests
No through windows anywhere: hand grips (100×30×7) and the lid pull
(60×25×7) are blind pockets — the through tenon slots and screw bores are filled at assembly.
