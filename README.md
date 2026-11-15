# crate1

A stackable crate with a slide-in lid, cut from 13 mm primed panels
on a MASSO CNC — and the **Kreg EDGE loose-tenon** integration test
(the sibling [crate2](https://github.com/glennswest/crate2) is the
same crate with CNC box-finger corners).

- **14 × 20 in OUTSIDE footprint** (355.6 × 508), 108 mm (4.25 in)
  usable inside, 158.5 tall over the feet.
- **Slide-in lid**: 6-deep grooves in the side walls, open at the
  front; the front wall is short so the lid slides in over its top
  edge. Blind finger-pull scoop, optional retention screw.
- **Stackable**: 2 feet per side wall register into matching top
  notches on the crate below (stack pitch 150.5); the notch floor
  sits above the lid groove so a stacked crate keeps the lid captured.
- **Corners**: end walls butt between the side walls on Kreg EDGE
  loose tenons. The CNC cuts THROUGH slots in the side walls (13 mm
  stock can't hide a face mortise — the tenon end shows flush
  outside) and engraves tick lines where the Kreg plunges the end
  wall edges. Edge plunge = tenon length − 13. Lock screws between
  tenons; glue makes it permanent.
- Bottom panel floats in stopped grooves.
- **Sealed** — no through windows: hand grips are blind pockets on
  the outer end-wall faces (small flip pre-ops), the lid pull is a
  blind scoop, and every through cut is filled at assembly. Nothing
  for insects or rodents.
- **Primer skims** — the bit strips the primed glue bands (butt
  faces on the side walls' inner faces, 0.3 deep) so the glue meets
  bare wood. No sanding.
- **Raw-wood production (v0.8.0)** — test articles are primed;
  production cuts from raw sanded lightweight ply with
  `PARAMS["primed"] = False` (skims auto-drop), then army-green or
  black stain, seal, airbrushed stencil logos, flat topcoat —
  schedule in docs/ASSEMBLY.md.
- **Soft-close drawer option (v0.11.0)** — three brass M4 insert
  bores per side wall (outer face, blind d6.75x10.5) matched to
  the **Accuride 3832-C18EC** full-extension soft-close slide:
  the crate side-hangs as a kitchen-style drawer and still lifts
  out (front disconnect). Same inserts take handles / cleats.
  `PARAMS["mount"]["on"] = False` for clean sides.
- **Cabinet**: [craterack](https://github.com/glennswest/craterack)
  runs four crates as soft-close drawers under a ~840 worktop
  (office/shop or lab).
- **One panel, TWO crates, two runs** — no sawing: the short run
  bores two 3/4in flip holes over the bed's own dog grid + the four
  mirrored grips; flip left-right onto two dogs (914 mm baseline,
  ~0.2 mm registration) and the long run cuts both crates complete.
  `output_*/sheet_layout.svg` is the map; files 00-07 remain for
  single-part re-cuts.
- **Gridfinity floor** — 7×11 blind socket grid (42 pitch, 37.8 sq
  × 2.8 + lattice relief bores) in the bottom's inside face; the
  floor stays sealed. `PARAMS["gridfinity"]["on"]` switches it off.

```
python3 generate.py     # -> output_primed/ + output_raw/ (.svg + .nc)
python3 stick.py        # -> /Volumes/MASSO/crate1/ (numbered)
```

Blanks (part + ~8 mm margin each way): side wall 508 × 158.5 ×2
(chiral pair — cut A and B, not A twice), front 329.6 × 125, back
329.6 × 150.5, bottom 340.6 × 493, lid 340.8 × 494.5. Hardware: 12
Kreg tenons 8 × 22, 8 screws, glue.
