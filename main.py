#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

Writes one brutally honest changelog line (at most 160 characters) to
entry.txt in MAKEFUN_OUTPUT_DIR (or this script's directory as fallback).
Stdlib only, no network.
"""

import os
from pathlib import Path

ENTRY = "v1.9.3 \u2014 Known issue: 'just one more video' still resolves to 47 videos and 2:14 a.m."


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
    script_dir = Path(__file__).resolve().parent
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or str(script_dir)
    out_path = Path(out_dir) / "entry.txt"
    try:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(ENTRY, encoding="utf-8")
    except OSError:
        # Fall back to the script directory if the requested dir is unusable.
        out_path = script_dir / "entry.txt"
        out_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
