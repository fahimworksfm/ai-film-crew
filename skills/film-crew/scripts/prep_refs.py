#!/usr/bin/env python3
"""Build one-face character references: front body with the face covered | back | portrait.

    python3 prep_refs.py SRC_DIR OUT_DIR

SRC_DIR holds, per person:
    <Name>_Full_Body.jpg   three equal panels: front, side, back
    <Name>_Portrait.jpg    head and shoulders
Needs: pip install "opencv-python-headless<5" pillow numpy
"""
import argparse
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

CASCADE = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")


def face_box(im):
    grey = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2GRAY)
    found = CASCADE.detectMultiScale(grey, 1.1, 6, minSize=(40, 40))
    return max(found, key=lambda r: r[2] * r[3]) if len(found) else None


def build(sheet, portrait, dst):
    im = Image.open(sheet).convert("RGB")
    pw, h = im.width // 3, im.height
    front, back = im.crop((0, 0, pw, h)), im.crop((2 * pw, 0, 3 * pw, h))
    box = face_box(front)
    if box is None:
        return "no face found in the front view; cover it by hand"
    x, y, fw, fh = map(int, box)
    ImageDraw.Draw(front).ellipse((x - fw * .05, y + fh * .12, x + fw * 1.05, y + fh * 1.12), fill=(225, 225, 225))

    face = Image.open(portrait).convert("RGB")
    box = face_box(face)
    cx = box[0] + box[2] / 2 if box is not None else face.width / 2
    cw = min(int(face.height * pw / h), face.width)
    left = int(min(max(cx - cw / 2, 0), face.width - cw))
    face = face.crop((left, 0, left + cw, face.height))
    scale = min(pw / face.width, h / face.height)
    face = face.resize((round(face.width * scale), round(face.height * scale)))

    out = Image.new("RGB", (pw * 3, h), "white")
    out.paste(front, (0, 0))
    out.paste(back, (pw, 0))
    out.paste(face, (2 * pw + (pw - face.width) // 2, (h - face.height) // 2))
    out.save(dst, quality=93)
    return f"saved {dst}. Look at it: exactly one face should be visible"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src", type=Path)
    ap.add_argument("out", type=Path)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    sheets = sorted(a.src.glob("*_Full_Body.jpg"))
    if not sheets:
        raise SystemExit(f"no *_Full_Body.jpg in {a.src}")
    for sheet in sheets:
        name = sheet.name.removesuffix("_Full_Body.jpg")
        portrait = a.src / f"{name}_Portrait.jpg"
        print(name + ":", build(sheet, portrait, a.out / f"{name}_Reference.jpg") if portrait.exists()
              else f"missing {portrait.name}")


if __name__ == "__main__":
    main()
