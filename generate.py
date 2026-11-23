#!/usr/bin/env python3
"""crate1 - stackable crate with a slide-in lid, from 13 mm primed
panels - and the Kreg EDGE loose-tenon integration test.

A 14 x 20 in OUTSIDE footprint crate, 4.25 in (108 mm) usable inside:
  - SLIDE-IN LID: 6-deep grooves in the side wall inner faces, open
    at the front; the front wall stops at the groove bottom so the
    lid slides in over it. Finger-pull slot + optional retention
    screw dimple into the front wall top edge.
  - STACKABLE: each side wall carries 2 feet on its bottom edge and
    2 matching notches on its top edge - the crate above registers
    positively. The notch floor sits 4 above the lid groove so the
    lid stays captured under a stacked crate. Stack pitch 150.5.
  - KREG EDGE CORNERS (the owner's loose-tenon joiner - thetable's
    rail->wall joint, tried here on cheap stock): the end walls butt
    between the side walls; the CNC cuts THROUGH slots in the side
    walls (13 stock cannot hide a face mortise - the tenon end shows
    flush outside, paint it or call it a detail) and ENGRAVES tick
    lines on the end wall faces where the Kreg plunges the edge
    mortises. Set the edge plunge to (tenon length - 13) or trim the
    tenons. Lock screws between the tenons (dry-build rule: tenons
    align, screws lock, glue makes it permanent).
  - bottom panel floats in stopped grooves (no exit holes).

Pure Python 3, no deps. Per-part SVG + MASSO .nc, single d6.35 end
mill, Z0 = stock top, snap-out tabs, SAFE START (G53 Z0 -> XY -> Z),
machine-top end park. All dimensions mm. Conventions follow
glennswest/thetable + benchbox.
"""
import math
import os

VERSION = "0.24.0"

PARAMS = {
    "t": 11.95,             # MACHINE-MEASURED 2026-11-19 (DRO 0.4705 in
                            # over spoilboard zero, tip on board top)
    # OUTSIDE footprint: 14 x 20 in. (Meant inside? Set these to
    # inside + 2*t and regenerate.)
    "crate": {"w": 355.6, "d": 508.0},
    "inside_h": 108.0,      # usable: bottom panel top -> lid underside
    "groove_d": 6.0,        # panel/lid grooves into the wall faces
    "fit": 0.5,             # groove width over t; top notch over foot
    "slide": 0.8,           # lid width clearance across its grooves
    "panel_clear": 1.0,     # bottom panel undersize (both dims)
    "foot_h": 8.0,          # stacking feet height = top notch depth
    "bot_clear": 4.0,       # bottom panel underside above the bottom line
    "rim": 12.0,            # wall top above the lid groove top
    "foot_w": 60.0,
    "foot_from_end": 100.0,  # foot/notch centers from each wall end
    # Kreg EDGE loose tenons through the side walls into the end wall
    # edges. slot = t x w + fit each way; tenon end flush OUTSIDE.
    "tenon": {"t": 8.0, "w": 22.0, "fit": 0.2, "len": 38.0},
    # NO through windows (insects/rodents): grips are BLIND pockets
    # on the OUTER faces, cut as a pre-op with the blank flipped
    "hand_grip": {"on": True, "w": 100.0, "h": 30.0, "depth": 7.0,
                  "center_z": 70.0},   # center height above the feet
    "pull": {"w": 60.0, "h": 25.0, "depth": 7.0, "from_front": 35.0},
    # Accessory mount grid, matched to the ACCURIDE 3832-C18EC
    # 18in full-extension soft-close slide (kitchen-drawer feel;
    # Accuride's own fixing spec is M4 screws, head <= d9.6 x 2.5).
    # Inserts: E-Z LOK 400-M4 brass knife-thread, 9.5 long, 17/64
    # (6.75) bore -> blind d6.75 x 10.5, 2.5 web to the inner face.
    # xs = slide setback 3.0 + drawer-member holes 35.1 / 128.0 /
    # ~420.3 (rear slot, +-1 slack - VERIFY on the test article
    # against the real slide before production). z 110 = slide
    # centerline; the 45.7 profile spans 87.2-132.8, inside the
    # flat outer-face band. ASYMMETRIC pattern -> chiral pre-ops
    # side_wall_a_mount / side_wall_b_mount, cut OUTER FACE UP.
    # Same inserts also take handles / cleats / ganging screws.
    # Visible on the show face - on=False for clean-sided crates.
    "mount": {"on": True, "d": 6.75, "depth": 9.5, "z": 110.0,
              "xs": (38.1, 131.0, 423.3),
              "slide": "Accuride 3832-C18EC"},
    # STOCK FINISH: the test articles cut from primed panels; the
    # production run is RAW sanded lightweight ply (stained army
    # green / black, stenciled). primed=False drops every skim -
    # glue bonds raw wood directly. Mic the new sheet -> set t.
    "primed": True,
    # PVA won't bond to primer: skim the glue bands to bare wood
    # with the bit (owner: no sanding). ext = overshoot past the
    # mating wall face, hidden margin inside the joint. Only
    # emitted when primed=True.
    "skim": {"d": 0.3, "ext": 0.5},
    # Gridfinity sockets in the bottom panel's INSIDE face, blind
    # (the floor is the pest seal - nothing goes through). A straight
    # 37.8 sq x 2.8 pocket on the 42 pitch captures the bin foot's
    # vertical band (37.2 wide, h 0.8-2.6) below the top chamfer:
    # full-profile 41.5 sockets would leave 0.5 webs that crumble in
    # panel stock; this leaves 4.2 webs and fits any multi-cell bin
    # (feet are per-cell). Blind corner dimples relieve the bit
    # radius for the foot corners.
    # cell 37.8 confirmed snug by bin test with lap-finished
    # walls (matches crate2 v0.22.2)
    "gridfinity": {"on": True, "pitch": 42.0, "cell": 37.8,
                   "depth": 2.8},
    # 48x48 panel saw-cut layout (output/sheet_layout.svg): blanks =
    # part + margin each way, kerf between saw cuts
    "sheet": {"w": 1219.2, "h": 1219.2,  # nominal 48x48 panel
              # Nest frame: centered on the FLIP DOG column, not the
              # panel. nest_x0 is travel-limited (work x >= -15 on
              # the slats); the side-2 panel spans [-35.3, 1183.9].
              # Panel width must be >= 1217 to cover the nest.
              "nest_x0": 20.0, "edge_y": 6.0,
              "gap_x": 7.0, "gap_y": 12.0,
              # machine window in WORK coords (spoilboard origin vs
              # travel): toolpaths must stay inside
              "win": (-15.0, 1201.8, 1160.1),
              # FLIP registration (owner: reuse bed pin positions,
              # better accuracy): ONE 3/4in dog in the spoilboard
              # grid's MIDDLE column, TOP hole (x = mid slat row
              # 591.936 = (470.581+713.291)/2 from 09_pins, y =
              # 50.8 + 10*101.6). 591.936 is the grid's symmetry
              # axis, so the flipped hole lands on the SAME dog.
              # Rotation + y come from the BOTTOM fence pins; the
              # LEFT fence pins come OUT for the long run (the
              # panel overhangs them). Dog stick-up above the slat
              # must be <= 18 (panel 13 + safe_z margin 5).
              # TWO 3/4in flip dogs (owner: pins to flip on,
              # good registration). Holes bored over the bed grid's
              # x=834.646 column (right slat midline) at y 50.8 and
              # 965.2 - a 914 baseline. After the left-right flip
              # (axis = mid column 591.936) they land on the LEFT
              # column (349.226) holes at the same heights: drop two
              # dogs there. Dog stick-up <= 18 above the slat.
              # v0.19 (owner): ONE registration rule - both runs
              # hard on bottom + left fence; flip back into the
              # same corner. Dogs = oversize CHECK pins in waste.
              "flip": {"dog_d": 19.05, "check_slack": 4.0,
                       "keepout_r": 20.0, "min_sep": 500.0,
                       # the BOLTED spoilboard's as-cut dog grid
                       # (09_pins v0.3.3) - we never cut the bed:
                       # check dogs go in EXISTING holes only
                       "bed_cols": (92.229, 349.226, 591.936,
                                    834.645, 1091.643),
                       "bed_rows": (50.8, 152.4, 254.0, 355.6,
                                    457.2, 660.4, 762.0, 863.6,
                                    965.2, 1066.8)}},
    "engrave_d": 0.5,       # Kreg centerline ticks
    "gcode": {"tool_d": 6.35, "feed": 1800.0, "plunge": 500.0,
              "engrave_feed": 1200.0, "rpm": 18000, "stepdown": 4.0,
              # overcut 1.3 (0.2 and 0.8 both skinned on this
              # lightweight ply - thickness swings ~+1 over the
              # measured spot; slats are sacrificial)
              "stepover": 2.4, "safe_z": 6.0, "overcut": 1.3,
              "tab_h": 3.0, "tab_w": 8.0},
}

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
# end-of-file park: mid-X at the FRONT at full height (the owner's
# machine park, spindle within reach)
PARK = ["G53 Z0", "G53 X610.000 Y30.000"]
# machine-coord zero programming (12_set_xyz) - spoilboard-measured
CNC_ZERO = {"origin": (18.184, 68.584),   # fence-corner XY0, machine
            "slat_z": -13.650}            # slat top, machine Z
PARTS = {}   # every written part, for the sheet files
COLORS = {"CUT": "#000000", "POCKET": "#1f6fd0", "BLIND": "#e07b00",
          "THRU": "#c0169c", "ENGRAVE": "#1a8a3c", "MARK": "#9a9a9a"}


def offset_poly(pts, r):
    """Offset a closed polygon OUTWARD by r (miter corners) -
    thetable's method. Returns the toolpath polygon."""
    if pts[0] == pts[-1]:
        pts = pts[:-1]
    n = len(pts)
    area = sum(pts[i][0] * pts[(i + 1) % n][1]
               - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    s = 1.0 if area > 0 else -1.0
    lines = []
    for i in range(n):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % n]
        dx, dy = x1 - x0, y1 - y0
        ll = math.hypot(dx, dy)
        if ll < 1e-9:
            continue
        lines.append((x0 + s * dy / ll * r, y0 - s * dx / ll * r,
                      dx, dy))
    out = []
    for i in range(len(lines)):
        px, py, dx1, dy1 = lines[i - 1]
        qx, qy, dx2, dy2 = lines[i]
        den = dx1 * dy2 - dy1 * dx2
        if abs(den) < 1e-9:
            out.append((qx, qy))
            continue
        t = ((qx - px) * dy2 - (qy - py) * dx2) / den
        out.append((px + dx1 * t, py + dy1 * t))
    return out


class Part:
    """outline: True = the w x h rect, or a closed polygon point
    list. reliefs = thru bores clearing concave corners for the
    round bit (placed in the WASTE, so the mating edge stays square).
    Pockets with depth >= stock are THROUGH windows (no drop piece -
    serpentine-cleared)."""

    def __init__(self, name, desc, w, h, outline=True):
        self.name, self.desc, self.w, self.h = name, desc, w, h
        self.outline = outline
        self.dims, self.thrus, self.pockets = [], [], []
        self.engraves, self.marks, self.notes = [], [], []
        self.reliefs = []
        self.bores = []

    def dimple(self, x, y, label, depth=2.0):
        self.dims.append((x, y, depth, label))

    def thru(self, x, y, label):
        self.thrus.append((x, y, label))

    def relief(self, x, y):
        self.reliefs.append((x, y))

    def pocket(self, x0, y0, x1, y1, depth, label):
        self.pockets.append((x0, y0, x1, y1, depth, label))

    def bore(self, x, y, d, depth, label):
        """Round bore > tool_d: orbit-cleared, blind (depth < t) or
        through."""
        self.bores.append((x, y, d, depth, label))

    def engrave_line(self, x0, y0, x1, y1):
        self.engraves.append([(x0, y0), (x1, y1)])

    def mark_circle(self, x, y, d, label):
        self.marks.append(("c", x, y, d, label))

    def mark_line(self, x0, y0, x1, y1, label):
        self.marks.append(("l", x0, y0, x1, y1, label))

    def note(self, x, y, text):
        self.notes.append((x, y, text))

    def outline_pts(self):
        if self.outline is True:
            return [(0, 0), (self.w, 0), (self.w, self.h),
                    (0, self.h)]
        return self.outline

    # ---------------- SVG ----------------
    def svg_elems(self, ox=0.0, oy=0.0):
        L = [f'<g transform="translate({ox},{oy})">']
        if self.outline:
            pts = self.outline_pts()
            d = "M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in pts) \
                + " Z"
            L.append(f'<path d="{d}" fill="none" '
                     f'stroke="{COLORS["CUT"]}" stroke-width="0.8"/>')
        for x0, y0, x1, y1, dp, lb in self.pockets:
            col = COLORS["THRU"] if dp >= PARAMS["t"] else \
                COLORS["POCKET"]
            L.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" '
                     f'height="{y1 - y0}" fill="{col}" '
                     f'fill-opacity="0.25" stroke="{col}" '
                     f'stroke-width="0.4"><title>{lb}</title></rect>')
        for x, y, dp, lb in self.dims:
            L.append(f'<circle cx="{x}" cy="{y}" r="3.0" fill="none" '
                     f'stroke="{COLORS["BLIND"]}" stroke-width="0.5">'
                     f'<title>{lb}</title></circle>')
        for x, y, lb in self.thrus:
            L.append(f'<circle cx="{x}" cy="{y}" r="3.0" fill="none" '
                     f'stroke="{COLORS["THRU"]}" stroke-width="0.7">'
                     f'<title>{lb}</title></circle>')
        for x, y, d, dp, lb in self.bores:
            L.append(f'<circle cx="{x}" cy="{y}" r="{d / 2}" '
                     f'fill="none" stroke="{COLORS["BLIND"]}" '
                     f'stroke-width="0.7"><title>{lb}</title>'
                     '</circle>')
        for x, y in self.reliefs:

            L.append(f'<circle cx="{x}" cy="{y}" r="3.18" fill="none" '
                     f'stroke="{COLORS["THRU"]}" stroke-width="0.4" '
                     f'stroke-dasharray="1.5,1.5">'
                     '<title>corner relief</title></circle>')
        for pts in self.engraves:
            d = "M " + " L ".join(f"{x:.2f} {y:.2f}" for x, y in pts)
            L.append(f'<path d="{d}" fill="none" '
                     f'stroke="{COLORS["ENGRAVE"]}" stroke-width="0.5"/>')
        for mk in self.marks:
            if mk[0] == "c":
                _, x, y, d, lb = mk
                L.append(f'<circle cx="{x}" cy="{y}" r="{d / 2}" '
                         f'fill="none" stroke="{COLORS["MARK"]}" '
                         f'stroke-width="0.4" stroke-dasharray="2,2">'
                         f'<title>{lb}</title></circle>')
            else:
                _, x0, y0, x1, y1, lb = mk
                L.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" '
                         f'y2="{y1}" stroke="{COLORS["MARK"]}" '
                         f'stroke-width="0.4" stroke-dasharray="2,2">'
                         f'<title>{lb}</title></line>')
        for x, y, t in self.notes:
            L.append(f'<text x="{x}" y="{y}" font-size="5" '
                     f'fill="#555">{t}</text>')
        L.append(f'<text x="0" y="{self.h + 10}" font-size="5" '
                 f'fill="#555">{self.name} {self.w:.0f}x{self.h:.0f} '
                 f'- crate1 v{VERSION}</text>')
        L.append("</g>")
        return L

    def svg(self):
        m = 15.0
        L = [f'<svg xmlns="http://www.w3.org/2000/svg" '
             f'viewBox="{-m} {-m} {self.w + 2 * m} {self.h + 2 * m}" '
             f'width="{(self.w + 2 * m) * 3}" '
             f'height="{(self.h + 2 * m) * 3}">',
             f'<title>{self.name} - crate1 v{VERSION}</title>',
             f'<desc>{self.desc}</desc>']
        L += self.svg_elems()
        L.append("</svg>")
        return "\n".join(L) + "\n"

    # ---------------- MASSO g-code ----------------
    def nc_features(self, C, ox=0.0, oy=0.0):
        L, G, rapid, up = C["L"], C["G"], C["rapid"], C["up"]
        td, r = G["tool_d"], G["tool_d"] / 2.0
        st = PARAMS["t"]
        thru_z = -(st + G["overcut"])
        L.append(f"(-- {self.name} features --)")
        for x0, y0, dp, lb in self.dims:
            rapid(x0 + ox, y0 + oy)
            L.append(f"G1 Z{-dp:.3f} F{G['plunge']:.0f}")
            up()
        for bx, by, bdi, dp, lb in self.bores:
            ro = (bdi - td) / 2.0
            zf = -min(dp, st + G["overcut"]) if dp < st else thru_z
            rapid(bx - ro + ox, by + oy)
            z = 0.0
            while z > zf + 1e-6:
                z = max(zf, z - 2.0)
                L.append(f"G1 Z{z:.3f} F{G['plunge']:.0f}")
                L.append(f"G2 X{bx - ro + ox:.3f} Y{by + oy:.3f} "
                         f"I{ro:.3f} J0.000 F{G['feed']:.0f}")
            up()
        for px0, py0, px1, py1, dp, lb in self.pockets:
            x0, y0 = px0 + ox, py0 + oy
            x1, y1 = px1 + ox, py1 + oy
            ix0, iy0, ix1, iy1 = x0 + r, y0 + r, x1 - r, y1 - r
            if ix1 < ix0:
                ix0 = ix1 = (x0 + x1) / 2
            if iy1 < iy0:
                iy0 = iy1 = (y0 + y1) / 2
            zf = -min(dp, st + G["overcut"]) if dp < st \
                else thru_z
            # rip along the LONG axis - never the short one (the
            # "wiggle" chatter the owner saw on tall grooves), then
            # ONE clean full-depth wall lap (finish skim)
            along_x = (ix1 - ix0) >= (iy1 - iy0)
            z = 0.0
            while z > zf + 1e-6:
                z = max(zf, z - G["stepdown"])
                rapid(ix0, iy0)
                L.append(f"G1 Z{z:.3f} F{G['plunge']:.0f}")
                if along_x:
                    L.append(f"G1 X{ix1:.3f} F{G['feed']:.0f}")
                    at_far, v = True, iy0
                    while v < iy1 - 1e-6:
                        v = min(iy1, v + G["stepover"])
                        L.append(f"G1 Y{v:.3f} F{G['feed']:.0f}")
                        L.append(f"G1 X{(ix0 if at_far else ix1):.3f} "
                                 f"F{G['feed']:.0f}")
                        at_far = not at_far
                else:
                    L.append(f"G1 Y{iy1:.3f} F{G['feed']:.0f}")
                    at_far, v = True, ix0
                    while v < ix1 - 1e-6:
                        v = min(ix1, v + G["stepover"])
                        L.append(f"G1 X{v:.3f} F{G['feed']:.0f}")
                        L.append(f"G1 Y{(iy0 if at_far else iy1):.3f} "
                                 f"F{G['feed']:.0f}")
                        at_far = not at_far
                up()
            if ix1 > ix0 and iy1 > iy0:
                L.append("(pocket wall finish lap)")
                rapid(ix0, iy0)
                L.append(f"G1 Z{zf:.3f} F{G['plunge']:.0f}")
                for xx, yy in ((ix1, iy0), (ix1, iy1),
                               (ix0, iy1), (ix0, iy0)):
                    L.append(f"G1 X{xx:.3f} Y{yy:.3f} "
                             f"F{G['feed']:.0f}")
                up()
        for pts in self.engraves:
            rapid(pts[0][0] + ox, pts[0][1] + oy)
            L.append(f"G1 Z{-PARAMS['engrave_d']:.3f} "
                     f"F{G['plunge']:.0f}")
            for x, y in pts[1:]:
                L.append(f"G1 X{x + ox:.3f} Y{y + oy:.3f} "
                         f"F{G['engrave_feed']:.0f}")
            up()
        for x0, y0, lb in list(self.thrus) \
                + [(x, y, "relief") for x, y in self.reliefs]:
            rapid(x0 + ox, y0 + oy)
            z = 0.0
            while z > thru_z + 1e-6:
                z = max(thru_z, z - td)
                L.append(f"G1 Z{z:.3f} F{G['plunge']:.0f}")
                if z > thru_z + 1e-6:
                    L.append("G0 Z1.00")
            up()

    def nc_outline(self, C, ox=0.0, oy=0.0):
        if not self.outline:
            return
        L, G, rapid, up = C["L"], C["G"], C["rapid"], C["up"]
        r = G["tool_d"] / 2.0
        st = PARAMS["t"]
        thru_z = -(st + G["overcut"])
        tab_z = -(st - G["tab_h"])
        pts = [(x + ox, y + oy) for x, y in self.outline_pts()]
        # ROUGH at +0.3 (leaves a skin on the part edge), then one
        # light full-depth FINISH pass at the true line - same
        # recipe as the grip skim: clean edges off the machine
        rough = offset_poly(pts, r + 0.3)
        fin = offset_poly(pts, r)

        def trace(path, z):
            # tabs ONLY on envelope segments (the part's outer
            # extremes) - NEVER on recessed segments: notch
            # floors, foot roots, stacking seats are female joint
            # surfaces and a tab stub there ruins the fit (owner)
            bx0 = min(p[0] for p in path)
            bx1 = max(p[0] for p in path)
            by0 = min(p[1] for p in path)
            by1 = max(p[1] for p in path)

            def on_envelope(sx, sy, ex, ey):
                if abs(sy - ey) < 0.01:
                    return (abs(sy - by0) < 1.0
                            or abs(sy - by1) < 1.0)
                if abs(sx - ex) < 0.01:
                    return (abs(sx - bx0) < 1.0
                            or abs(sx - bx1) < 1.0)
                return False

            L.append(f"G1 Z{z:.3f} F{G['plunge']:.0f}")
            for i in range(len(path)):
                sx, sy = path[i]
                ex, ey = path[(i + 1) % len(path)]
                seg = math.hypot(ex - sx, ey - sy)
                if z < tab_z and seg > 3 * G["tab_w"] \
                        and on_envelope(sx, sy, ex, ey):
                    # TRIANGLE tab (owner: thin/fat/thin pares
                    # easy): ramp up to the apex at mid, ramp
                    # straight back down - feather ends, 3mm core
                    mx, my = (sx + ex) / 2, (sy + ey) / 2
                    ux, uy = (ex - sx) / seg, (ey - sy) / seg
                    t0 = (mx - ux * G["tab_w"] / 2,
                          my - uy * G["tab_w"] / 2)
                    t1 = (mx + ux * G["tab_w"] / 2,
                          my + uy * G["tab_w"] / 2)
                    L.append(f"G1 X{t0[0]:.3f} Y{t0[1]:.3f} "
                             f"F{G['feed']:.0f}")
                    L.append(f"G1 X{mx:.3f} Y{my:.3f} "
                             f"Z{tab_z:.3f} F{G['feed']:.0f}")
                    L.append(f"G1 X{t1[0]:.3f} Y{t1[1]:.3f} "
                             f"Z{z:.3f} F{G['feed']:.0f}")
                L.append(f"G1 X{ex:.3f} Y{ey:.3f} F{G['feed']:.0f}")

        L.append(f"(-- {self.name} outline, snap-out tabs --)")
        z = 0.0
        while z > thru_z + 1e-6:
            z = max(thru_z, z - G["stepdown"])
            rapid(*rough[0])
            trace(rough, z)
        L.append(f"(-- {self.name} outline FINISH skim --)")
        rapid(*fin[0])
        trace(fin, thru_z)
        up()

    def nc(self):
        C = _nc_ctx(self.name, self.desc)
        self.nc_features(C)
        self.nc_outline(C)
        C["L"] += ["M5", "M9"] + PARK + ["M30"]
        return "\n".join(C["L"]) + "\n"

    def write(self):
        PARTS[self.name] = self
        with open(os.path.join(OUT, self.name + ".svg"), "w") as f:
            f.write(self.svg())
        with open(os.path.join(OUT, self.name + ".nc"), "w") as f:
            f.write(self.nc())
        print(f"  {self.name}  ({self.w:.1f} x {self.h:.1f})")


def _nc_ctx(name, desc, guards=()):
    """Shared preamble + rapid/up helpers (SAFE START: the first XY
    rapid injects the descent to safe Z). guards = (x, y) points
    (the flip DOGS during the long run): any rapid passing within
    25mm JUMPS to Z+20 for that move - dogs stay full height, the
    toolpath goes over them."""
    G = PARAMS["gcode"]
    L = [f"({name} - crate2 v{VERSION})",
         f"({(desc or '').replace('(', '').replace(')', '')[:90]})",
         f"(MASSO / ISO; single d{G['tool_d']:.2f} end mill; units "
         "mm; Z0 = STOCK TOP)",
         "(SAFE START: full Z retract, XY move, only then Z down)",
         "(G55 XY0 = the BLANK lower-left corner; Z0 = stock top)",
         "(G55 = CRATE workspace, programmed by 12_set_xyz)",
         "G21 G90 G94 G17",
         "G55",
         "G53 Z0",
         f"M3 S{G['rpm']:.0f}",
         "M8  (coolant relay = dust collection ON)"]
    first = [True]
    last = [None]

    def _near_guard(x, y):
        if last[0] is None:
            return False
        ax, ay = last[0]
        for gx, gy in guards:
            dx, dy = x - ax, y - ay
            L2 = dx * dx + dy * dy
            t = 0.0 if L2 == 0 else max(0.0, min(1.0,
                ((gx - ax) * dx + (gy - ay) * dy) / L2))
            if math.hypot(ax + t * dx - gx,
                          ay + t * dy - gy) < 25.0:
                return True
        return False

    def rapid(x, y):
        jump = not first[0] and _near_guard(x, y)
        if jump:
            L.append("G0 Z20.00  (jump the flip dog)")
        L.append(f"G0 X{x:.3f} Y{y:.3f}")
        if first[0]:
            first[0] = False
            L.append(f"G0 Z{G['safe_z']:.2f}")
        elif jump:
            L.append(f"G0 Z{G['safe_z']:.2f}")
        last[0] = (x, y)

    def up():
        L.append(f"G0 Z{G['safe_z']:.2f}")

    return {"L": L, "G": G, "rapid": rapid, "up": up}


def mirrored(p, name, desc):
    """Mirror a part about its vertical centerline (x -> w - x). The
    two side walls are chiral - the grooves live on the INNER face
    and the lid groove exits the front - so B is A mirrored, both
    cut inner-face-up."""
    q = Part(name, desc, p.w, p.h,
             outline=True if p.outline is True else
             [(p.w - x, y) for x, y in reversed(p.outline_pts())])
    q.dims = [(p.w - x, y, d, lb) for x, y, d, lb in p.dims]
    q.thrus = [(p.w - x, y, lb) for x, y, lb in p.thrus]
    q.reliefs = [(p.w - x, y) for x, y in p.reliefs]
    q.bores = [(p.w - x, y, d, dp, lb)
               for x, y, d, dp, lb in p.bores]
    q.pockets = [(p.w - x1, y0, p.w - x0, y1, dp, lb)
                 for x0, y0, x1, y1, dp, lb in p.pockets]
    q.engraves = [[(p.w - x, y) for x, y in pts]
                  for pts in p.engraves]
    for mk in p.marks:
        if mk[0] == "c":
            _, x, y, d, lb = mk
            q.marks.append(("c", p.w - x, y, d, lb))
        else:
            _, x0, y0, x1, y1, lb = mk
            q.marks.append(("l", p.w - x0, y0, p.w - x1, y1, lb))
    q.notes = [(max(0.0, p.w - x - 80), y, t) for x, y, t in p.notes]
    return q


def build():
    P = PARAMS
    t = P["t"]
    W, D = P["crate"]["w"], P["crate"]["d"]
    gd, fit = P["groove_d"], P["fit"]
    base = P["foot_h"]                   # relieved bottom line
    g1y0 = base + P["bot_clear"]         # bottom groove (panel under)
    g1y1 = g1y0 + t + fit
    floor_top = g1y0 + t
    lid_u = floor_top + P["inside_h"]    # lid underside = groove bottom
    g2y0, g2y1 = lid_u, lid_u + t + fit  # lid groove
    H = g2y1 + P["rim"]                  # side wall total height
    nf = H - P["foot_h"]                 # top stacking-notch floor
    fw_h = lid_u - base                  # front wall height (lid slides over)
    bw_h = H - base                      # back wall height
    iw, idp = W - 2 * t, D - 2 * t       # interior
    r = P["gcode"]["tool_d"] / 2.0
    # (r - cover)/sqrt(2): drill covers the corner by 0.6 - a true
    # dogbone (r/sqrt(2) was tangent = zero clearance, interfered)
    off = (r - 0.6) * 0.7071

    # stacking feet / top notches (side walls only)
    fe, fw2 = P["foot_from_end"], P["foot_w"] / 2.0
    nw2 = fw2 + fit
    feet = [(fe - fw2, fe + fw2), (D - fe - fw2, D - fe + fw2)]
    nots = [(fe - nw2, fe + nw2), (D - fe - nw2, D - fe + nw2)]

    # Kreg tenon slots: through the side walls into the end wall
    # edges. Slot center 6.5 off each end (= mid end-wall thickness).
    tn = P["tenon"]
    sw2, sh2 = (tn["t"] + tn["fit"]) / 2.0, (tn["w"] + tn["fit"]) / 2.0
    # heights (crate Z): clear of the bottom groove (top 25.5) and,
    # at the front, below the lid groove (bottom 133)
    front_tz = [40.0, 0.0, lid_u - 12.0 - sh2]
    front_tz[1] = (front_tz[0] + front_tz[2]) / 2.0
    rear_tz = [40.0, 0.0, H - 10.5 - sh2]
    rear_tz[1] = (rear_tz[0] + rear_tz[2]) / 2.0
    front_lock = [(front_tz[0] + front_tz[1]) / 2,
                  (front_tz[1] + front_tz[2]) / 2]
    rear_lock = [(rear_tz[0] + rear_tz[1]) / 2,
                 (rear_tz[1] + rear_tz[2]) / 2]

    print(f"heights: wall {H:.1f}, front wall {fw_h:.1f}, back wall "
          f"{bw_h:.1f}, lid under {lid_u:.1f}, stack pitch "
          f"{H - P['foot_h']:.1f}")

    # ---------------- side walls (chiral pair) --------------------
    (f1a, f1b), (f2a, f2b) = feet
    (n1a, n1b), (n2a, n2b) = nots
    pts = [(0, base), (f1a, base), (f1a, 0), (f1b, 0), (f1b, base),
           (f2a, base), (f2a, 0), (f2b, 0), (f2b, base), (D, base),
           (D, H),
           (n2b, H), (n2b, nf), (n2a, nf), (n2a, H),
           (n1b, H), (n1b, nf), (n1a, nf), (n1a, H),
           (0, H)]
    p = Part("side_wall_a",
             f"LEFT side wall {D:.0f} x {H:.1f} - drawn INNER FACE "
             "UP, front end at x=0. Feet below, stacking notches "
             "above, lid groove exits the FRONT, bottom groove "
             "stopped. Kreg tenon slots are THROUGH - tenon ends "
             "show flush on the outer face.",
             D, H, outline=pts)
    # corner reliefs: notch floors + feet roots (the mating foot /
    # notch mouth needs the fillet gone)
    for na, nb in nots:
        p.relief(na + off, nf + off)
        p.relief(nb - off, nf + off)
    for fa, fb in feet:
        p.relief(fa - off, base - off)
        p.relief(fb + off, base - off)
    # primer skims (INNER face): the butt-joint glue bands where the
    # end-wall edges land - 0.3 off, glue meets bare wood. Cut before
    # the slots (list order); hidden inside the joints. Primed test
    # stock only - raw production ply glues as-is.
    if P["primed"]:
        sk = P["skim"]
        p.pocket(0, base, t + sk["ext"], base + fw_h, sk["d"],
                 "primer skim - front wall butt face glue band")
        p.pocket(D - t - sk["ext"], base, D, base + bw_h, sk["d"],
                 "primer skim - back wall butt face glue band")
    # grooves (INNER face): bottom stopped, lid open at the front
    p.pocket(t - gd, g1y0, D - t + gd, g1y1, gd,
             "bottom panel groove, stopped both ends")
    p.pocket(-(gd + 2), g2y0, D - t, g2y1, gd,
             "lid groove - OPEN at the front edge, stopped at the "
             "back wall inner face")
    # Kreg tenon slots + lock screw clearances, both ends
    for cx, tzs, lks in ((t / 2.0, front_tz, front_lock),
                         (D - t / 2.0, rear_tz, rear_lock)):
        for cz in tzs:
            p.pocket(cx - sw2, cz - sh2, cx + sw2, cz + sh2,
                     t + 1.0,
                     "Kreg loose-tenon slot, THROUGH - tenon into "
                     "the end wall edge, end flush outside")
        for cz in lks:
            p.thru(cx, cz, "lock screw clearance d6 into the end "
                   "wall edge")
    mt = P["mount"]
    if mt["on"]:
        for mx in mt["xs"]:
            p.mark_circle(mx, mt["z"], mt["d"],
                          "M4 insert bore - OUTER face, cut in the "
                          "side_wall_*_mount pre-op")
    p.mark_line(0, g2y0, 0, g2y1, "lid slides IN here")
    p.note(150, H - 25, "INNER face up - grooves on this face")
    p.write()
    q = mirrored(p, "side_wall_b",
                 f"RIGHT side wall {D:.0f} x {H:.1f} - side_wall_a "
                 "MIRRORED (chiral pair), drawn INNER FACE UP, front "
                 "end at x=D side. Cut this file, not A twice.")
    q.write()
    if mt["on"]:
        # The slide hole pattern is asymmetric, so A and B need
        # chiral pre-ops. Cut outer-face-up, then the left-right
        # blank flip maps pre-op x -> D - x in the wall file frame:
        # A's pre-op bores at D - xs, B's at xs.
        for mnm, mxs in (("side_wall_a_mount",
                          [D - x for x in mt["xs"]]),
                         ("side_wall_b_mount", list(mt["xs"]))):
            m = Part(mnm,
                     f"accessory-mount pre-op for {mnm[:11]} - "
                     "OUTER FACE UP: run on that blank BEFORE its "
                     "wall file, then flip left-right (same bottom "
                     "edge down). Blind d6.75 x 10.5 bores for "
                     "E-Z LOK 400-M4 brass inserts, matched to the "
                     f"{mt['slide']} drawer member (M4 pan/button "
                     "heads). CHIRAL - do not swap A/B.",
                     D, H, outline=False)
            for mx in mxs:
                m.bore(mx, mt["z"], mt["d"], mt["depth"],
                       "M4 insert bore d6.75 x 10.5, blind")
            for x0, y0, x1, y1 in ((0, 0, D, 0), (D, 0, D, H),
                                   (D, H, 0, H), (0, H, 0, 0)):
                m.mark_line(x0, y0, x1, y1,
                            "blank/part boundary - NOT cut here")
            m.write()

    # ---------------- end walls -----------------------------------
    def end_wall(name, wh, tzs, desc):
        p = Part(name, desc, iw, wh)
        # bottom groove: OPEN both ends (the floor panel runs past
        # into the side wall grooves; the exits hide in the butt
        # joint faces)
        p.pocket(-(gd + 2), P["bot_clear"],
                 iw + gd + 2, P["bot_clear"] + t + fit, gd,
                 "bottom panel groove, open both ends (exits hidden "
                 "in the corner joints)")
        # Kreg edge-mortise centerline ticks (tool registers on this
        # INNER face; plunge the end edges at these lines)
        for cz in tzs:
            y = cz - base
            p.engrave_line(0, y, 15, y)
            p.engrave_line(iw - 15, y, iw, y)
        p.note(20, wh - 10,
               "Kreg EDGE: plunge the end edges at the engraved "
               f"ticks - mortise depth = tenon len - {t:.0f}")
        if P["hand_grip"]["on"]:
            hg = P["hand_grip"]
            p.mark_circle(iw / 2, hg["center_z"] - base, 40,
                          "blind hand grip on the OUTER face - cut "
                          "by the _grip pre-op, not this file")
        return p

    end_wall("front_wall", fw_h, front_tz,
             f"front wall {iw:.1f} x {fw_h:.1f} - SHORT: its top "
             "edge is the lid groove bottom, the lid slides in over "
             "it (and the retention screw lands in it). Butts "
             "between the side walls - Kreg tenons + lock screws."
             ).write()
    end_wall("back_wall", bw_h, rear_tz,
             f"back wall {iw:.1f} x {bw_h:.1f} - full height. Butts "
             "between the side walls - Kreg tenons + lock screws."
             ).write()

    # hand grips: BLIND pockets on the OUTER faces, their own
    # pre-op files (outer face up, flip the blank for the wall file;
    # a grip tolerates a few mm of registration error)
    if P["hand_grip"]["on"]:
        hg = P["hand_grip"]

        def grip(name, ww, wh):
            p = Part(name, "hand grip pre-op - OUTER FACE UP: run "
                     "on the blank BEFORE the wall file, then flip "
                     "the blank left-right (same bottom edge down). "
                     "Blind - no through windows (insects/rodents).",
                     ww, wh, outline=False)
            cy = hg["center_z"] - base
            p.pocket(ww / 2 - hg["w"] / 2, cy - hg["h"] / 2,
                     ww / 2 + hg["w"] / 2, cy + hg["h"] / 2,
                     hg["depth"],
                     f"hand grip {hg['depth']:.0f} deep, blind")
            for x0, y0, x1, y1 in ((0, 0, ww, 0), (ww, 0, ww, wh),
                                   (ww, wh, 0, wh), (0, wh, 0, 0)):
                p.mark_line(x0, y0, x1, y1,
                            "blank/part boundary - NOT cut here")
            p.write()

        grip("front_wall_grip", iw, fw_h)
        grip("back_wall_grip", iw, bw_h)

    # ---------------- bottom panel --------------------------------
    bw = iw + 2 * gd - P["panel_clear"]
    bd = idp + 2 * gd - P["panel_clear"]
    gf = P["gridfinity"]
    gfnx, gfny = int(iw // gf["pitch"]), int(idp // gf["pitch"])
    p = Part("bottom",
             f"bottom panel {bw:.1f} x {bd:.1f} - floats in the "
             "stopped grooves, captured at glue-up. "
             + (f"Gridfinity {gfnx}x{gfny} blind socket grid on the "
                "INSIDE face - cut that face UP."
                if gf["on"] else "Plain rectangle."),
             bw, bd)
    if gf["on"]:
        cs2, gdp = gf["cell"] / 2.0, gf["depth"]
        gx0 = (bw - gfnx * gf["pitch"]) / 2.0
        gy0 = (bd - gfny * gf["pitch"]) / 2.0
        for i in range(gfnx):
            js = range(gfny) if i % 2 == 0 else range(gfny - 1, -1, -1)
            for j in js:                       # serpentine columns
                cx = gx0 + (i + 0.5) * gf["pitch"]
                cy = gy0 + (j + 0.5) * gf["pitch"]
                p.pocket(cx - cs2, cy - cs2, cx + cs2, cy + cs2,
                         gdp, "gridfinity socket")
        # one blind relief bore per lattice junction clears the foot
        # corners of all 4 surrounding sockets (corner dist 2.97 < r)
        for i in range(gfnx + 1):
            js = range(gfny + 1) if i % 2 == 0 \
                else range(gfny, -1, -1)
            for j in js:                       # serpentine columns
                p.dimple(gx0 + i * gf["pitch"],
                         gy0 + j * gf["pitch"],
                         "lattice relief - foot corners, blind",
                         depth=gdp)
        p.note(gx0, 8, f"gridfinity {gfnx}x{gfny} @ {gf['pitch']:.0f}"
               f" - sockets {gf['cell']:.1f} sq x {gdp:.1f} deep")
    p.write()

    # ---------------- lid -----------------------------------------
    lw = iw + 2 * gd - P["slide"]
    ll = (D - t) - 0.5
    ch = 5.0   # rear corner chamfers clear the groove-end fillets
    p = Part("lid",
             f"slide-in lid {lw:.1f} x {ll:.1f} - front edge y=0, "
             "flush with the crate front; rear corners chamfered to "
             "clear the groove-end fillets. Rides the side grooves "
             "over the front wall top edge.",
             lw, ll,
             outline=[(0, 0), (lw, 0), (lw, ll - ch), (lw - ch, ll),
                      (ch, ll), (0, ll - ch)])
    pu = P["pull"]
    p.pocket(lw / 2 - pu["w"] / 2, pu["from_front"] - pu["h"] / 2,
             lw / 2 + pu["w"] / 2, pu["from_front"] + pu["h"] / 2,
             pu["depth"], "finger pull scoop, blind - slide the lid "
             "by its rear wall")
    p.dimple(lw / 2, t / 2.0,
             "optional retention screw - down into the front wall "
             "top edge")
    p.mark_line(0, 0, lw, 0, "FRONT edge (slides in this end first)")
    p.write()

    print(f"\nblanks needed (part + ~8 margin each way, 13 mm "
          f"primed stock):")
    for nm, w, h, n in (("side_wall", D, H, 2), ("front_wall", iw,
                        fw_h, 1), ("back_wall", iw, bw_h, 1),
                        ("bottom", bw, bd, 1), ("lid", lw, ll, 1)):
        print(f"  {nm:12s} {w:6.1f} x {h:6.1f}  x{n}")
    print(f"hardware: 12 Kreg tenons {tn['t']:.0f}x{tn['w']:.0f} "
          f"(edge plunge = len - {t:.0f}), 8 lock screws, glue")

    pl = sheet_nest()
    flip_spots(pl)
    sheet_layout(pl)
    sheet_files(pl)


def rotated(p, name):
    """90-degree rotation for the sheet nest only: (x, y) ->
    (y, w - x). The cut part is identical - it just lies sideways
    on the panel."""
    q = Part(name, p.desc, p.h, p.w,
             outline=True if p.outline is True else
             [(y, p.w - x) for x, y in p.outline_pts()])
    q.dims = [(y, p.w - x, d, lb) for x, y, d, lb in p.dims]
    q.thrus = [(y, p.w - x, lb) for x, y, lb in p.thrus]
    q.reliefs = [(y, p.w - x) for x, y in p.reliefs]
    q.bores = [(y, p.w - x, d, dp, lb)
               for x, y, d, dp, lb in p.bores]
    q.pockets = [(y0, p.w - x1, y1, p.w - x0, dp, lb)
                 for x0, y0, x1, y1, dp, lb in p.pockets]
    q.engraves = [[(y, p.w - x) for x, y in pts]
                  for pts in p.engraves]
    for mk in p.marks:
        if mk[0] == "c":
            _, x, y, d, lb = mk
            q.marks.append(("c", y, p.w - x, d, lb))
        else:
            _, x0, y0, x1, y1, lb = mk
            q.marks.append(("l", y0, p.w - x0, y1, p.w - x1, lb))
    q.notes = [(y, p.w - x, tx) for x, y, tx in p.notes]
    return q


def sheet_nest():
    """TWO crates nested on one 48x48 panel - no sawing. The four
    side walls and one front/back pair lie rotated 90 in a column
    on the right; lids + bottoms stack on the left; the last
    front/back lie flat in the top band."""
    sh = PARAMS["sheet"]
    x1, ey = sh["nest_x0"], sh["edge_y"]
    gx, gy = sh["gap_x"], sh["gap_y"]
    lid, bot = PARTS["lid"], PARTS["bottom"]
    fw, bw = PARTS["front_wall"], PARTS["back_wall"]
    rsa = rotated(PARTS["side_wall_a"], "side_wall_a_r")
    rsb = rotated(PARTS["side_wall_b"], "side_wall_b_r")
    rfw = rotated(fw, "front_wall_r")
    rbw = rotated(bw, "back_wall_r")
    # Wall block LEFT (machine Y window is only 1160 - no tall top
    # band), big panels RIGHT, one flat front wall over the big
    # columns' seam, clear of the flip dog at (591.9, 1066.8).
    xs1 = x1                       # side wall col 1
    xs2 = xs1 + rsa.w + gx         # side wall col 2
    xe = xs2 + rsa.w + gx          # end-wall col: 2 backs + 1 front
    xb1 = xe + rbw.w + gx          # big col 1
    xb2 = xb1 + lid.w + gx         # big col 2
    y2 = ey + rsa.h + gy           # side wall row 2
    yb2 = ey + lid.h + gy          # bottoms above lids
    yt = yb2 + bot.h + gy          # top band over the big cols
    return [(rsa, xs1, ey), (rsb, xs1, y2),
            (rsb, xs2, ey), (rsa, xs2, y2),
            (rbw, xe, ey), (rbw, xe, ey + rbw.h + gy),
            (rfw, xe, ey + 2 * (rbw.h + gy)),
            (lid, xb1, ey), (bot, xb1, yb2),
            (lid, xb2, ey), (bot, xb2, yb2),
            (fw, xb1 + 131.5, yt)]


def flip_spots(pl):
    """Pick the two flip-dog spots INSIDE nest waste (owner: no
    more dog holes in the middle of parts). Scans the sheet for
    points >= keepout_r+tool clear of every part, inside the
    machine window, >= 30 from sheet edges; takes the farthest-
    apart valid pair (needs min_sep for rotation stiffness).
    Stores side-A bore positions in fl["dogs"] (the SOCKETS and
    the physical holes sit at the MIRROR of these)."""
    sh, G = PARAMS["sheet"], PARAMS["gcode"]
    fl = sh["flip"]
    fl["axis_x"] = sh["w"] / 2.0
    A = fl["axis_x"]
    wn = sh["win"]
    clear = fl["keepout_r"] + G["tool_d"] / 2.0
    boxes = [(ox, oy, ox + p.w, oy + p.h) for p, ox, oy in pl]
    cands = []
    for x in fl["bed_cols"]:
        for y in fl["bed_rows"]:
            if y > wn[2] - 12.0:
                continue
            ax = 2 * A - x          # side-A bore position
            if not (15.0 <= ax <= wn[1] - 12.0):
                continue
            if all(x < b[0] - clear or x > b[2] + clear
                   or y < b[1] - clear or y > b[3] + clear
                   for b in boxes):
                cands.append((x, y))
    best, bd = None, 0.0
    import itertools
    for a, b in itertools.combinations(cands, 2):
        d = math.hypot(a[0] - b[0], a[1] - b[1])
        if d > bd:
            bd, best = d, (a, b)
    if not best or bd < fl["min_sep"]:
        raise SystemExit(f"*** flip_spots: no EXISTING bed dog "
                         f"hole pair clears the nest (best sep "
                         f"{bd:.0f} < {fl['min_sep']:.0f})")
    (s1, s2) = sorted(best, key=lambda p: (p[1], p[0]))
    fl["sockets"] = (s1, s2)
    fl["dogs"] = ((2 * A - s1[0], s1[1]), (2 * A - s2[0], s2[1]))
    print(f"flip spots: EXISTING bed dogs {s1[0]:.1f},{s1[1]:.1f}"
          f" + {s2[0]:.1f},{s2[1]:.1f} (sep {bd:.0f}) - panel "
          f"holes in waste; fences are the datum, axis {A:.1f}")


def sheet_layout(pl):
    """The nest map: both crates' parts in place + the spoilboard
    FENCE PINS (09_pins d8 at the X/Y zero lines) that register the
    panel for both runs."""
    sh = PARAMS["sheet"]
    W, H = sh["w"], sh["h"]
    L = [f'<svg xmlns="http://www.w3.org/2000/svg" '
         f'viewBox="-30 -30 {W + 60} {H + 95}" '
         f'width="{(W + 60) * 0.75}" height="{(H + 95) * 0.75}">',
         f'<title>sheet_layout - crate v{VERSION}</title>',
         f'<rect x="0" y="0" width="{W}" height="{H}" fill="none" '
         f'stroke="#000" stroke-width="1.5"/>']
    for p, ox, oy in pl:
        L += p.svg_elems(ox, oy)
    for v in (80.0, 610.0, 1140.0):
        for cx, cy in ((v, -4.0), (-4.0, v)):
            L.append(f'<circle cx="{cx}" cy="{cy}" r="4" '
                     f'fill="none" stroke="#c0169c" '
                     f'stroke-width="1.2"/>')
    fl = sh["flip"]
    for sx, sy in fl["sockets"]:
        L.append(f'<circle cx="{sx}" cy="{sy}" '
                 f'r="{fl["dog_d"] / 2}" fill="none" '
                 f'stroke="#c0169c" stroke-width="1.6"/>')
    L.append(f'<text x="{fl["sockets"][0][0] - 120}" '
             f'y="{fl["sockets"][0][1] - 16}" font-size="16" '
             f'fill="#c0169c">check-dog holes (oversize, in '
             f'waste) - dogs must drop in after the flip</text>')
    L.append(f'<text x="0" y="{H + 45}" font-size="16" fill="#555">'
             f'48 x 48 panel, TWO crates, no sawing. ONE RULE, '
             f'BOTH RUNS: hard on bottom + left fence pins. 04 '
             f'cuts the check sockets (sheet off). Flip '
             f'left-right back into the same corner - the dogs '
             f'must drop through the check holes.</text>')
    L.append("</svg>")
    with open(os.path.join(OUT, "sheet_layout.svg"), "w") as f:
        f.write("\n".join(L) + "\n")
    used = max(ox + p.w for p, ox, oy in pl)
    tall = max(oy + p.h for p, ox, oy in pl)
    wn = sh["win"]
    if used + 3.3 > wn[1] or tall + 3.3 > wn[2] \
            or min(ox for p, ox, oy in pl) - 3.3 < wn[0]:
        print("  *** TRAVEL GUARD: nest exceeds the machine window"
              f" {wn} - DO NOT CUT, fix the layout")
    print(f"sheet layout -> {os.path.basename(OUT)}/sheet_layout.svg (2 crates, "
          f"uses {used:.0f} x {tall:.0f}, window x<={wn[1]:.0f} "
          f"y<={wn[2]:.0f})")


def _clear_hole(C, hx, hy, ro, zf, G):
    """Spiral-out thru bore: orbits from inside out at every depth
    level so the FULL hole face is cleared - no slug, no core
    (same fix as spoilboard v0.3.3)."""
    L, rapid, up = C["L"], C["rapid"], C["up"]
    radii = []
    r = min(0.45 * G["tool_d"], ro)
    while r < ro - 0.01:
        radii.append(r)
        r += 0.4 * G["tool_d"]
    radii.append(ro)
    rapid(hx, hy)
    z = 0.0
    while z > zf + 1e-6:
        z = max(zf, z - 2.0)
        L.append(f"G1 X{hx:.3f} Y{hy:.3f} F{G['feed']:.0f}")
        L.append(f"G1 Z{z:.3f} F{G['plunge']:.0f}")
        for rr in radii:
            L.append(f"G1 X{hx + rr:.3f} Y{hy:.3f} "
                     f"F{G['feed']:.0f}")
            L.append(f"G2 X{hx + rr:.3f} Y{hy:.3f} I{-rr:.3f} "
                     f"J0.000 F{G['feed']:.0f}")
    up()


def sheet_files(pl):
    """Short run, long run, done - TWO-PIN flip on the bed's own
    dog grid (owner: pins to flip on, good registration): the SHORT
    RUN bores two 3/4in holes directly over the x=834.646 dog
    column's holes at y 50.8 and 965.2 (a 914 baseline), plus the 4
    end-wall grips mirrored about the grid's symmetry axis x =
    591.936. Flip LEFT-RIGHT, same bottom edge down: the holes land
    on the LEFT dog column (349.226) - drop a 3/4in dog in each and
    the panel is registered to ~0.2 end to end. The left fence pins
    stay out for both runs (the panel overhangs their line);
    side-1 placement only needs the left edge ~17mm (+-4) past the
    left pin line, bottom edge on the bottom fence.
    """
    P = PARAMS
    sh, hg, G = P["sheet"], P["hand_grip"], P["gcode"]
    A = sh["flip"]["axis_x"]

    C = _nc_ctx("sheet_short_run",
                "SHORT RUN - full 48x48 panel, future BOTTOM "
                "face up, hard on BOTTOM + LEFT fence pins. Bores "
                "2 oversize check holes (in waste) + grips + "
                "insert bores, mirrored about w/2.")
    L, rapid, up = C["L"], C["rapid"], C["up"]
    fl = sh["flip"]
    ro = (fl["dog_d"] + fl["check_slack"] - G["tool_d"]) / 2.0
    # registration holes get 1.0 overcut (not the usual 0.2): ply
    # thickness varies and the dogs MUST pass clean; the slat spot
    # below is sacrificial (owner: holes skinned at the bottom)
    zf = -(P["t"] + 1.0)
    for hx, hy in fl["dogs"]:
        _clear_hole(C, hx, hy, ro, zf, G)
    g = Part("sheet_grips", "", sh["w"], sh["h"], outline=False)
    tr = G["tool_d"] / 2.0
    gn = 0
    for p, ox, oy in pl:
        if not (p.name.startswith("front_wall")
                or p.name.startswith("back_wall")):
            continue
        if p.name.endswith("_r"):
            cx, cy = hg["center_z"] - P["foot_h"], p.h / 2.0
            gw, gh = hg["h"], hg["w"]
        else:
            cx, cy = p.w / 2.0, hg["center_z"] - P["foot_h"]
            gw, gh = hg["w"], hg["h"]
        ax, ay = ox + cx, oy + cy
        mx = 2 * A - ax
        x0, y0 = mx - gw / 2, ay - gh / 2
        x1, y1 = mx + gw / 2, ay + gh / 2
        gn += 1
        gp = Part(f"grip_{gn}", "", sh["w"], sh["h"], outline=False)
        gp.pocket(x0, y0, x1, y1, hg["depth"],
                  f"{p.name} grip, mirrored (far side)")
        gp.nc_features(C)
        # finish skim right here - the bit is already in the grip
        fx0, fy0 = x0 - 0.3 + tr, y0 - 0.3 + tr
        fx1, fy1 = x1 + 0.3 - tr, y1 + 0.3 - tr
        L.append("(grip finish skim)")
        rapid(fx0, fy0)
        L.append(f"G1 Z{-hg['depth']:.3f} F{G['plunge']:.0f}")
        for xx, yy in ((fx1, fy0), (fx1, fy1),
                       (fx0, fy1), (fx0, fy0)):
            L.append(f"G1 X{xx:.3f} Y{yy:.3f} F{G['feed']:.0f}")
        up()
    mt = P["mount"]
    if mt["on"]:
        # mark-driven: each wall part carries its insert-bore marks,
        # already mapped through mirrored()/rotated(), so chirality
        # is free - just mirror each mark about the flip axis.
        for p, ox, oy in pl:
            for mk in p.marks:
                if mk[0] != "c" or "insert bore" not in mk[4]:
                    continue
                ax, ay = ox + mk[1], oy + mk[2]
                g.bore(2 * A - ax, ay, mt["d"], mt["depth"],
                       f"{p.name} M4 insert bore, mirrored")
    g.nc_features(C)
    C["L"] += ["M5", "M9"] + PARK + ["M30"]
    with open(os.path.join(OUT, "sheet_short_run.nc"), "w") as f:
        f.write("\n".join(C["L"]) + "\n")

    C2 = _nc_ctx("clear_flip_slugs",
                 "UTILITY - re-cuts both flip holes FULL FACE in "
                 "place, eating any stuck slug. Run after the "
                 "short run, panel still pinned, before the flip. "
                 "Safe to re-run.")
    for hx, hy in fl["dogs"]:
        _clear_hole(C2, hx, hy, ro, zf, G)
    C2["L"] += ["M5", "M9"] + PARK + ["M30"]
    with open(os.path.join(OUT, "clear_flip_slugs.nc"), "w") as f:
        f.write("\n".join(C2["L"]) + "\n")

    C = _nc_ctx("sheet_long_run",
                "LONG RUN - flip left-right, back HARD into the "
                "same bottom + left fence corner (one rule, both "
                "runs). The 2 dogs must drop through the check "
                "holes - if one will not enter, STOP and reseat. "
                "All features, then outlines on tabs. Raptor the "
                "webs first.", guards=fl["sockets"])
    for p, ox, oy in pl:
        C["L"].append(f"(==== {p.name} @ {ox:.0f},{oy:.0f} "
                      f"features ====)")
        p.nc_features(C, ox, oy)
    for p, ox, oy in pl:
        C["L"].append(f"(==== {p.name} @ {ox:.0f},{oy:.0f} "
                      f"outline ====)")
        p.nc_outline(C, ox, oy)
    C["L"] += ["M5", "M9"] + PARK + ["M30"]
    with open(os.path.join(OUT, "sheet_long_run.nc"), "w") as f:
        f.write("\n".join(C["L"]) + "\n")
    print("sheet route -> sheet_short_run.nc + sheet_long_run.nc "
          "(2 crates; flip left-right onto the two 3/4in dogs)")


def write_set_xyz():
    """12_set_xyz - programs G55, the crate workspace: XY0 = the
    fence corner (same XY as spoilboard G54), Z0 = top of the
    t-thick board on the slats. Run ONCE; persists in the
    controller. Re-run only when board thickness changes."""
    o, t = CNC_ZERO["origin"], PARAMS["t"]
    z = CNC_ZERO["slat_z"] + t
    L = [f"(set_xyz - crate1 v{VERSION})",
         f"(programs G55 -> machine X{o[0]:.3f} Y{o[1]:.3f} "
         f"Z{z:.3f})",
         f"(XY0 = fence corner; Z0 = top of {t:.2f} stock on slats)",
         "(no touching needed - works through tool offsets)",
         "(all crate2 files select G55; spoilboard G54 untouched)",
         "(re-run only if board thickness changes)",
         "(confirm: parks over XY0, feeds DOWN to work Z0 - tip)",
         "(kisses the board corner. M00, CYCLE START parks)",
         "G21 G90",
         f"G10 L2 P2 X{o[0]:.3f} Y{o[1]:.3f} Z{z:.3f}",
         "G55",
         "G53 Z0",
         "G0 X0.000 Y0.000",
         "G0 Z5.000",
         "G1 Z0.000 F300",
         "M00"] + PARK + ["M30"]
    with open(os.path.join(OUT, "set_xyz.nc"), "w") as f:
        f.write("\n".join(L) + "\n")
    print("set_xyz -> set_xyz.nc (programs G55)")


if __name__ == "__main__":
    # Two complete trees per run: output_primed/ (the on-hand primed
    # test panels, with skims) and output_raw/ (production raw sanded
    # lightweight ply, no skims). stick.py syncs primed by default,
    # raw with `python3 stick.py raw`.
    print(f"crate1 v{VERSION}")
    base = os.path.dirname(os.path.abspath(__file__))
    for primed in (True, False):
        for gfon in (True, False):
            PARAMS["primed"] = primed
            PARAMS["gridfinity"]["on"] = gfon
            OUT = os.path.join(
                base,
                ("output_primed" if primed else "output_raw")
                + ("" if gfon else "_plain"))
            os.makedirs(OUT, exist_ok=True)
            print(f"== {os.path.basename(OUT)} ==")
            build()
            write_set_xyz()
    print("done -> output_[primed|raw][_plain]/ "
          "(plain = no gridfinity)")
