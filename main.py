#!/usr/bin/env python3
"""Monday, Reviewed in One Line.

Writes one line -- a review of my own Monday -- to /output/entry.txt.
No network, no reads outside this repository, no arguments.
"""

import os

LINE = (
    "Monday: 9 a.m. standup about the 10 a.m. standup, an inbox that "
    "answered itself, and a train that apologised twice. Two stars."
)


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if len(LINE) > 200:
        raise SystemExit(f"entry line is {len(LINE)} chars, over the 200-char limit")
    out_dir = os.path.abspath(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(out_path, "r", encoding="utf-8") as f:
        if f.read().rstrip("\n") != LINE:
            raise SystemExit("entry.txt does not match the expected line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
