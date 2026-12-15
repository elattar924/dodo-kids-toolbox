#!/usr/bin/env python3
"""Translate an .srt file into Arabic, offline, with Argos Translate.

Usage:
    python Scripts/02_translate_srt.py Video_Automation/subtitles/take.srt
    python Scripts/02_translate_srt.py take.srt --from en --to ar
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pysubs2

from lib.common import get_logger


def main() -> None:
    ap = argparse.ArgumentParser(description="Translate subtitles offline")
    ap.add_argument("srt", help="input .srt file")
    ap.add_argument("--from", dest="src", default="en")
    ap.add_argument("--to", dest="dst", default="ar")
    ap.add_argument("--out", default=None, help="output .srt (default: name.ar.srt)")
    args = ap.parse_args()

    log = get_logger("translate")
    src = Path(args.srt)
    if not src.exists():
        raise SystemExit(f"file not found: {src}")

    import argostranslate.package as package
    import argostranslate.translate as translate

    log.info("checking language package %s -> %s", args.src, args.dst)
    installed = translate.get_installed_languages()
    have = {lang.code for lang in installed}
    if args.dst not in have or args.src not in have:
        package.update_package_index()
        available = package.get_available_packages()
        match = next(
            (p for p in available if p.from_code == args.src and p.to_code == args.dst),
            None,
        )
        if match is None:
            raise SystemExit(f"no Argos package for {args.src} -> {args.dst}")
        log.info("downloading package (one time)")
        package.install_from_path(match.download())

    from_lang = next(l for l in translate.get_installed_languages() if l.code == args.src)
    to_lang = next(l for l in translate.get_installed_languages() if l.code == args.dst)
    translator = from_lang.get_translation(to_lang)

    subs = pysubs2.load(str(src), encoding="utf-8")
    for line in subs:
        text = line.plaintext.strip()
        if text:
            line.text = translator.translate(text)

    out = Path(args.out) if args.out else src.with_suffix(f".{args.dst}.srt")
    subs.save(str(out))
    log.info("wrote %s", out)


if __name__ == "__main__":
    main()
