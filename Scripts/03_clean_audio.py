#!/usr/bin/env python3
"""Normalise loudness and trim silence with FFmpeg.

Usage:
    python Scripts/03_clean_audio.py Audio/voice/take.wav
    python Scripts/03_clean_audio.py take.wav --out clean.wav --target -16
"""
from __future__ import annotations

import argparse
from pathlib import Path

from lib.common import get_logger, require_ffmpeg, run


def main() -> None:
    ap = argparse.ArgumentParser(description="Loudness normalise + silence trim")
    ap.add_argument("audio", help="input audio file")
    ap.add_argument("--out", default=None, help="output file (default: name.clean.wav)")
    ap.add_argument("--target", type=float, default=-16.0, help="target LUFS, -16 for YouTube")
    ap.add_argument("--trim", action="store_true", help="also remove leading/trailing silence")
    args = ap.parse_args()

    log = get_logger("clean-audio")
    src = Path(args.audio)
    if not src.exists():
        raise SystemExit(f"file not found: {src}")
    ffmpeg = require_ffmpeg()
    out = Path(args.out) if args.out else src.with_name(src.stem + ".clean.wav")

    filters = [
        "highpass=f=80",
        "acompressor=threshold=-18dB:ratio=3:attack=10:release=200",
        f"loudnorm=I={args.target}:TP=-1.5:LRA=11",
    ]
    if args.trim:
        filters.insert(
            0,
            "silenceremove=start_periods=1:start_threshold=-45dB:"
            "stop_periods=1:stop_threshold=-45dB",
        )

    run([ffmpeg, "-y", "-i", str(src), "-af", ",".join(filters), "-ar", "48000", str(out)])
    log.info("wrote %s", out)


if __name__ == "__main__":
    main()
