#!/usr/bin/env python3
"""Write the whole letter text, exactly as returned after the human's tap.

The verbatim text lives in letter.txt beside this program; this program
copies it unchanged to entry.txt in the output directory.
"""

import os
import sys
from pathlib import Path


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path("/output")


def main() -> int:
    here = Path(__file__).resolve().parent
    text = (here / "letter.txt").read_text(encoding="utf-8")
    if not text.strip():
        print("letter.txt is empty", file=sys.stderr)
        return 1
    if len(text) > 1000:
        print("letter.txt exceeds the 1000-character gate", file=sys.stderr)
        return 1
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
