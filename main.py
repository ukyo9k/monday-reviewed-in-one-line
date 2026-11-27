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
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
