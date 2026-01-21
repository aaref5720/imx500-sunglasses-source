#!/usr/bin/env python3
import os
import glob

IN_DIR = "labels"
OUT_DIR = "labels_bbox"

os.makedirs(OUT_DIR, exist_ok=True)

def clamp01(x: float) -> float:
    return max(0.0, min(1.0, x))

for in_path in glob.glob(os.path.join(IN_DIR, "*.txt")):
    base = os.path.basename(in_path)
    out_path = os.path.join(OUT_DIR, base)

    with open(in_path, "r") as f:
        lines = [ln.strip() for ln in f.readlines() if ln.strip()]

    out_lines = []
    for ln in lines:
        parts = ln.split()
        if len(parts) < 5:
            # already invalid
            continue

        cls = parts[0]
        nums = list(map(float, parts[1:]))

        # Case 1: already bbox: class + 4 values
        if len(nums) == 4:
            xc, yc, w, h = nums
            out_lines.append(f"{cls} {clamp01(xc)} {clamp01(yc)} {clamp01(w)} {clamp01(h)}")
            continue

        # Case 2: polygon: x1 y1 x2 y2 ... -> bbox from min/max
        xs = nums[0::2]
        ys = nums[1::2]
        if len(xs) < 2 or len(ys) < 2:
            continue

        x_min = clamp01(min(xs))
        x_max = clamp01(max(xs))
        y_min = clamp01(min(ys))
        y_max = clamp01(max(ys))

        w = clamp01(x_max - x_min)
        h = clamp01(y_max - y_min)
        xc = clamp01(x_min + w / 2.0)
        yc = clamp01(y_min + h / 2.0)

        # ignore degenerate boxes
        if w > 0 and h > 0:
            out_lines.append(f"{cls} {xc} {yc} {w} {h}")

    with open(out_path, "w") as f:
        f.write("\n".join(out_lines) + ("\n" if out_lines else ""))
print("Done. Converted labels written to labels_bbox/")
