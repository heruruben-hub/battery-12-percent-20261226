#!/usr/bin/env python3
"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes one line — the battery's own excuse for dying at 12 percent —
to /output/entry.txt (or a path given as the first argument).
"""

import os
import sys

LINE = "I gave notice at 20%. At 12% I walked out, and I'm keeping the severance."


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140 or not line.strip():
        raise ValueError("entry must be 1-140 non-blank characters")


def main() -> int:
    validate(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
