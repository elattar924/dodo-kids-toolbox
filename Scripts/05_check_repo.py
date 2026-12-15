#!/usr/bin/env python3
"""Fail the build if the repository looks like it contains a secret.

Usage:
    python Scripts/05_check_repo.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from lib.common import REPO_ROOT

SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules", "output"}
SKIP_FILES = {"05_check_repo.py"}

PATTERNS = [
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("github token", re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}")),
    ("openai key", re.compile(r"sk-[A-Za-z0-9]{20,}")),
    ("google api key", re.compile(r"AIza[0-9A-Za-z_\-]{30,}")),
    ("aws key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("slack token", re.compile(r"xox[baprs]-[A-Za-z0-9\-]{10,}")),
]

BAD_FILES = {".env"}


def main() -> int:
    problems: list[str] = []

    for path in REPO_ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.name in SKIP_FILES:
            continue
        if path.name in BAD_FILES or path.name.startswith(".env."):
            problems.append(f"{path.relative_to(REPO_ROOT)}: secret file committed")
            continue
        if path.stat().st_size > 2_000_000:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for label, pattern in PATTERNS:
            if pattern.search(text):
                problems.append(f"{path.relative_to(REPO_ROOT)}: looks like a {label}")

    if problems:
        print("Secret check FAILED:")
        for problem in problems:
            print("  -", problem)
        return 1

    print("Secret check passed: no keys, tokens or .env files found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
