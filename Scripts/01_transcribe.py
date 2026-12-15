#!/usr/bin/env python3
"""Transcribe an audio file into an .srt subtitle file.

Usage:
    python Scripts/01_transcribe.py Audio/voice/take.mp3
    python Scripts/01_transcribe.py Audio/voice/take.mp3 --model small --language ar
"""
from __future__ import annotations

import argparse
from pathlib import Path

from lib.common import SUBS_DIR, get_logger


def fmt_time(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def write_srt(segments, out_path: Path) -> None:
    lines = []
    for i, seg in enumerate(segments, start=1):
        text = seg.text.strip()
        if not text:
            continue
        lines.append(str(i))
        lines.append(f"{fmt_time(seg.start)} --> {fmt_time(seg.end)}")
        lines.append(text)
        lines.append("")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description="Audio -> .srt with faster-whisper")
    ap.add_argument("audio", help="audio or video file to transcribe")
    ap.add_argument("--model", default="small", help="tiny, base, small, medium, large-v3")
    ap.add_argument("--language", default=None, help="ar, en, ... (default: auto detect)")
    ap.add_argument("--out", default=None, help="output .srt path")
    args = ap.parse_args()

    log = get_logger("transcribe")
    audio = Path(args.audio)
    if not audio.exists():
        raise SystemExit(f"file not found: {audio}")

    from faster_whisper import WhisperModel

    log.info("loading model %s (first run downloads it)", args.model)
    model = WhisperModel(args.model, device="cpu", compute_type="int8")

    log.info("transcribing %s", audio.name)
    segments, info = model.transcribe(str(audio), language=args.language, vad_filter=True)
    segments = list(segments)
    log.info("detected language: %s (%.0f%% sure)", info.language, info.language_probability * 100)

    out = Path(args.out) if args.out else SUBS_DIR / (audio.stem + ".srt")
    out.parent.mkdir(parents=True, exist_ok=True)
    write_srt(segments, out)
    log.info("wrote %s", out)


if __name__ == "__main__":
    main()
