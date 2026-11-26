#!/usr/bin/env python3
"""Print the roast-fridge entry line exactly as stored in entry.txt.

Resolves entry.txt next to this file, so it works from any cwd,
even on a read-only filesystem under `python3 -P -s /bot/main.py`."""
from pathlib import Path
import sys

def main() -> int:
    path = Path(__file__).resolve().parent / "entry.txt"
    text = path.read_text(encoding="utf-8")
    sys.stdout.write(text)
    if not text.endswith("\n"):
        sys.stdout.write("\n")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
