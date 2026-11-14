# crate1 — Assembly & Joinery (Kreg loose-tenon variant)

Drawings: `output/*.svg` (colors: black = through cut, blue =
pocket/groove, magenta = through window/bore, orange = screw dimple,
green = engraved line, grey dashed = reference mark).

## Cut order (stick: /Volumes/MASSO/crate1/)
00 side_wall_a → 01 side_wall_b → 02 front_wall → 03 back_wall →
04 bottom → 05 lid. Blanks cut inner-face-up; XY0 = blank lower-left,
Z0 = stock top. Brad-nail the margins ≥15 mm off every cut line —
the lid groove toolpath runs 8 mm PAST the front edge of the
side-wall blanks, keep that lane clear too.

**The side walls are a chiral pair.** A and B are mirrored programs
(grooves live on the inner face; the lid groove exits the front).
Cut one of each, never A twice.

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

## Assembly sequence
1. Dry-fit everything first — no glue.
2. Lay side_wall_a inner-face-up. Glue + insert tenons into the
   front and back wall edge mortises, drop the walls onto A's slots
   (tenons pass through; tap flush from outside).
3. Slide the **bottom panel** into the three grooves NOW — it floats,
   no glue. It cannot go in after the second side wall.
4. Glue the remaining tenons, cap with side_wall_b. Clamp across
   both directions, check diagonals, drive the 8 lock screws.
5. Sand the tenon ends flush on the outer faces.
6. Slide the lid in from the front: it rides the side grooves over
   the front wall's top edge. Finger-pull slot removes it; one
   optional screw through the lid dimple into the front wall top
   edge locks it for transport.

## Stacking
Feet (2 per side wall) drop into the top-edge notches of the crate
below — positive X/Y registration, pitch 150.5 mm, works rotated
180°. The notch floor sits 4 mm above the lid groove, so a stacked
crate holds the lid captured.
