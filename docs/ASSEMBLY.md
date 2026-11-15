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
00 side_wall_mount (run on BOTH side-wall blanks) →
01 side_wall_a → 02 side_wall_b → 03 front_wall_grip →
04 front_wall → 05 back_wall_grip → 06 back_wall → 07 bottom →
08 lid. side_wall_mount and the *_grip files are OUTER-FACE-UP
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

## Accessory mount grid (v0.10.0)
Each side wall's OUTER face carries three blind d9 x 11 bores at
x 100 / 254 / 408, center z 110 — thread in **brass M6 x 10
screw-in inserts** (same family as the spoilboard bed inserts,
short length for the 13 wall; a 2 mm web remains to the inner
face). Everything bolts on with M6 button heads + washers.

Rail options for side-hung drawer duty:
- **UHMW bar 3/4 x 1/2** — slickest slide, no finish needed; drill
  and counterbore 3 holes. The drawer feel winner.
- **CNC-cut ply rail** (508 x 25 x 13, 3 counterbored holes) — free
  from panel waste, stains with the crate; wax the bearing edge.
- **Aluminum angle 3/4 x 3/4 x 1/16** — stiffest, the horizontal
  leg doubles as a dust lip; hardware-store stock.
- **Ball-bearing drawer slides** (~450 full extension) — real
  drawer feel + soft close; mount through the slide's holes with
  M6 heads (fit varies by slide — verify hole lineup at z 110).

The rack side stays dumb: hardwood cleats or grooves the rails ride
in; a pan-head stop screw at each groove's front retains the drawer
(lift at full extension to remove the crate).

Other uses of the same pattern: bolt-on handles, a french cleat for
wall-hanging, ganging two crates side by side. Park black button
heads in empty inserts — reads as transit-case hardware on the
stained crates. The bores ARE visible on the show face: set
`PARAMS["mount"]["on"] = False` for clean-sided crates. The pattern
is symmetric about the wall center, so it survives the a/b mirror
and the sheet flip.

Cutting: the per-blank route runs **00 side_wall_mount** OUTER FACE
UP on both side-wall blanks first, flip left-right (same bottom
edge down), then the wall file — the same dance as the end-wall
grips. On the sheet route the bores join the short run
automatically (12 bores, mirrored about the flip axis).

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
