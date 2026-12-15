#!/usr/bin/env python3
"""Build a YouTube thumbnail with an Arabic title.

Needs Pillow built with libraqm for correct Arabic shaping (the normal pip wheel has it).

Usage:
    python Scripts/04_make_thumbnail.py --image Visuals/thumbnails/bg.png --title "مغامرة دودو"
"""
from __future__ import annotations

import argparse
from pathlib import Path

from lib.common import VISUALS_DIR, get_logger


def main() -> None:
    ap = argparse.ArgumentParser(description="Thumbnail with Arabic title")
    ap.add_argument("--image", required=True, help="background image")
    ap.add_argument("--title", required=True, help="Arabic title text")
    ap.add_argument("--font", default=str(VISUALS_DIR / "fonts" / "Cairo-Bold.ttf"))
    ap.add_argument("--out", default=None)
    ap.add_argument("--size", default="1280x720")
    args = ap.parse_args()

    log = get_logger("thumbnail")
    from PIL import Image, ImageDraw, ImageFont

    width, height = (int(x) for x in args.size.lower().split("x"))
    bg = Image.open(args.image).convert("RGB")
    bg = bg.resize((width, height))

    font_path = Path(args.font)
    if not font_path.exists():
        raise SystemExit(f"font not found: {font_path} (put Cairo-Bold.ttf in Visuals/fonts/)")

    size = int(height * 0.11)
    font = ImageFont.truetype(str(font_path), size, layout_engine=ImageFont.Layout.RAQM)

    draw = ImageDraw.Draw(bg)
    box = draw.textbbox((0, 0), args.title, font=font, direction="rtl", language="ar")
    text_w, text_h = box[2] - box[0], box[3] - box[1]
    x = (width - text_w) // 2
    y = height - text_h - int(height * 0.08)

    draw.rectangle(
        [x - 40, y - 30, x + text_w + 40, y + text_h + 30],
        fill=(0, 0, 0, 120),
    )
    draw.text((x, y - box[1]), args.title, font=font, fill="white", direction="rtl", language="ar")

    out = Path(args.out) if args.out else VISUALS_DIR / "thumbnails" / "thumbnail.jpg"
    out.parent.mkdir(parents=True, exist_ok=True)
    bg.save(out, quality=90)
    log.info("wrote %s", out)


if __name__ == "__main__":
    main()
