#!/usr/bin/env python3
"""Copy crate1's stick files into /Volumes/MASSO/crate1/.

Main folder = the sheet route in run order (set zero first);
the per-blank files live in crate1/blanks/ (rarely used).
Default = primed tree; `python3 stick.py raw` syncs raw."""
import glob
import os
import shutil
import subprocess
import sys

STICK, SUB = "/Volumes/MASSO", "crate1"
TREE = "output_raw" if "raw" in sys.argv[1:] else "output_primed"
HERE = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(HERE, TREE)
src_plain = os.path.join(HERE, TREE + "_plain")
MAIN = {"set_xyz": "00", "sheet_short_run": "01",
        "sheet_long_run": "02", "clear_flip_slugs": "03"}
BLANKS = {"side_wall_a_mount": "00", "side_wall_b_mount": "01",
          "side_wall_a": "02", "side_wall_b": "03",
          "front_wall_grip": "04", "front_wall": "05",
          "back_wall_grip": "06", "back_wall": "07",
          "bottom": "08", "lid": "09"}
if not os.path.isdir(STICK):
    sys.exit("MASSO stick not mounted")


def sync(dest, num, source=None):
    os.makedirs(dest, exist_ok=True)
    for f in glob.glob(os.path.join(dest, "*.nc"))             + glob.glob(os.path.join(dest, "._*")):
        try:
            os.remove(f)
        except FileNotFoundError:
            pass
    n = 0
    for base, nn in sorted(num.items(), key=lambda kv: kv[1]):
        p = os.path.join(source or src, base + ".nc")
        if os.path.exists(p):
            shutil.copyfile(p, os.path.join(dest, f"{nn}_{base}.nc"))
            n += 1
    return n


d = os.path.join(STICK, SUB)
n = sync(d, MAIN)
nb = sync(os.path.join(d, "blanks"), BLANKS)
# plain variant (no gridfinity) in its own subfolder
dp = os.path.join(d, "plain")
np_ = sync(dp, MAIN, src_plain)
npb = sync(os.path.join(dp, "blanks"), BLANKS, src_plain)
subprocess.run(["dot_clean", "-m", STICK], capture_output=True)
for f in glob.glob(os.path.join(d, "._*"))         + glob.glob(os.path.join(d, "blanks", "._*")):
    try:
        os.remove(f)
    except FileNotFoundError:
        pass
print(f"{SUB}: {n} -> {d}, {nb} -> blanks, "
      f"{np_}+{npb} -> plain (no gridfinity)")
