#!/usr/bin/env python3
"""Copy crate1's stick files into /Volumes/MASSO/crate1/, numbered
in cut order."""
import glob
import os
import shutil
import subprocess
import sys

STICK, SUB = "/Volumes/MASSO", "crate1"
# default = primed test-article files; `python3 stick.py raw` syncs
# the raw-production tree instead
TREE = "output_raw" if "raw" in sys.argv[1:] else "output_primed"
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), TREE)
NUM = {"side_wall_a_mount": "00", "side_wall_b_mount": "01",
       "side_wall_a": "02", "side_wall_b": "03",
       "front_wall_grip": "04", "front_wall": "05",
       "back_wall_grip": "06", "back_wall": "07",
       "bottom": "08", "lid": "09",
       "sheet_short_run": "10", "sheet_long_run": "11",
       "set_xyz": "12", "clear_flip_slugs": "13"}
if not os.path.isdir(STICK):
    sys.exit("MASSO stick not mounted")
d = os.path.join(STICK, SUB)
os.makedirs(d, exist_ok=True)
for f in glob.glob(os.path.join(d, "*.nc")) \
        + glob.glob(os.path.join(d, "._*")):
    try:
        os.remove(f)
    except FileNotFoundError:
        pass
n = 0
for base, num in sorted(NUM.items(), key=lambda kv: kv[1]):
    p = os.path.join(src, base + ".nc")
    if os.path.exists(p):
        shutil.copyfile(p, os.path.join(d, f"{num}_{base}.nc"))
        n += 1
subprocess.run(["dot_clean", "-m", STICK], capture_output=True)
for f in glob.glob(os.path.join(d, "._*")):
    try:
        os.remove(f)
    except FileNotFoundError:
        pass
print(f"{SUB}: {n} nc files -> {d}")
