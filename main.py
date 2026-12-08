#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only, no arguments,
no randomness, no clock, no network: fully deterministic.
"""

import os
import sys

LINE = (
    "I proved I'm not a robot by failing the CAPTCHA three times "
    "-- apparently the official test for humanity is being bad at proving it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
