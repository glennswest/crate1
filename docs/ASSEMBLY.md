# crate1 — Assembly & Joinery (Kreg loose-tenon variant)

Drawings: `output/*.svg` (colors: black = through cut, blue =
pocket/groove, magenta = through window/bore, orange = screw dimple,
green = engraved line, grey dashed = reference mark).

## Cut order (stick: /Volumes/MASSO/crate1/)
10 sheet_short_run + 11 sheet_long_run = the full-sheet route
(see Sheet routes below). Per-blank files:
00 side_wall_a → 01 side_wall_b → 02 front_wall_grip →
03 front_wall → 04 back_wall_grip → 05 back_wall → 06 bottom →
07 lid. The *_grip files are OUTER-FACE-UP pre-ops: run the grip
pocket on the blank's outer face first, flip the blank left-right
(same bottom edge down), then run the wall file. A grip tolerates a
few mm of registration error — no pins needed. Blanks cut inner-face-up; XY0 = blank lower-left,
Z0 = stock top. Brad-nail the margins ≥15 mm off every cut line —
the lid groove toolpath runs 8 mm PAST the front edge of the
side-wall blanks, keep that lane clear too.

**The side walls are a chiral pair.** A and B are mirrored programs
(grooves live on the inner face; the lid groove exits the front).
Cut one of each, never A twice.

## Sheet route (one 48 x 48 panel = TWO crates, no sawing)
`output/sheet_layout.svg` is the map: lids + bottoms in two columns
left, all four side walls rotated 90 in the right column plus one
rotated front/back pair in its spare slots, the last front/back flat
in the top band. Registration for BOTH runs is the spoilboard
**fence pins** (09_pins: d8 at the X/Y zero lines) - no holes in the
panel, no sockets in the bed:

1. Panel future BOTTOM face up, bottom + left edges butted on the
   fence pins. Brad the corners, run `10_sheet_short_run`: the four
   end-wall grips, mirrored about the panel centerline.
2. Pull the brads, flip the panel LEFT-RIGHT (same bottom edge
   down), butt the same fence again.
3. Brad the waste zones, run `11_sheet_long_run`: every feature for
   both crates, then every outline on snap-out tabs. Snap out, done.

The only cross-side alignment error is the panel's width error vs
`PARAMS["sheet"]["w"]` (1219.2) - a grip tolerates a few mm, but mic
the panel and set the param if the stock runs off-size. Per-part
files 00-07 remain for re-cuts of a single part on an offcut.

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

## Glue prep — the machine strips the primer (v0.3.0)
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
