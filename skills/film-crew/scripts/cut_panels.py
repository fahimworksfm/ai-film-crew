#!/usr/bin/env python3
"""Cut a storyboard page into single panels by finding the gutters.

    python3 cut_panels.py PAGE OUT_DIR PREFIX [--dark]

--dark is for pages with black gutters. Needs: pip install pillow numpy
"""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image


def runs(mask, shortest):
    out, start = [], None
    for i, on in enumerate([*mask, False]):
        if on and start is None:
            start = i
        elif not on and start is not None:
            if i - start >= shortest:
                out.append((start, i))
            start = None
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("prefix")
    ap.add_argument("--dark", action="store_true")
    a = ap.parse_args()
    im = Image.open(a.page).convert("RGB")
    g = np.asarray(im.convert("L")).astype(float)
    h, w = g.shape

    def content(part, axis):
        if a.dark:
            return ~((part.std(axis=axis) < 6) & (part.mean(axis=axis) < 45))
        return (part > 195).mean(axis=axis) < .99

    boxes = []
    for y0, y1 in runs(content(g, 1), h // 20):
        for x0, x1 in runs(content(g[y0:y1], 0), w // 20):
            inner = runs(content(g[y0:y1, x0:x1], 1), h // 20)
            if inner:
                boxes.append((x0, y0 + inner[0][0], x1, y0 + inner[-1][1]))
    a.out.mkdir(parents=True, exist_ok=True)
    for i, (l, t, r, b) in enumerate(boxes, 1):
        im.crop((l + 3, t + 3, r - 3, b - 3)).save(a.out / f"{a.prefix}_{i:02d}.png")
    print(f"{len(boxes)} panels. Compare that with the page: pale or touching panels can be missed")


if __name__ == "__main__":
    main()
