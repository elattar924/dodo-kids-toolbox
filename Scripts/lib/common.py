"""Shared helpers for the Dodo Kids scripts."""
from __future__ import annotations

import logging
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
AUDIO_DIR = REPO_ROOT / "Audio"
VISUALS_DIR = REPO_ROOT / "Visuals"
SUBS_DIR = REPO_ROOT / "Video_Automation" / "subtitles"
OUTPUT_DIR = REPO_ROOT / "Video_Automation" / "output"


def get_logger(name: str) -> logging.Logger:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        datefmt="%H:%M:%S",
    )
    return logging.getLogger(name)


def require_ffmpeg() -> str:
    exe = shutil.which("ffmpeg")
    if not exe:
        sys.exit("FFmpeg not found. Install it from https://ffmpeg.org and try again.")
    return exe


def run(cmd: list[str]) -> None:
    """Run a command and fail loudly with its output."""
    print("+", " ".join(cmd))
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        sys.stderr.write(result.stderr[-2000:])
        raise SystemExit(f"command failed ({result.returncode}): {' '.join(cmd)}")
