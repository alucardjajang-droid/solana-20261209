#!/usr/bin/env python3
"""Solana lowest-price prediction entry.

Writes one line to entry.txt: the predicted lowest SOL price in USD
for the next 24 hours, with a short reason anchored on the tested
8 December low. The sealed gate accepts 1 to 180 characters, so the
line is kept tight and every number in it is a checked market fact.
"""

import os
import shutil
import sys

ENTRY = (
    "SOL low $58.58: 8 Dec $59.14-$0.56=$58.58, $61.16-$2.58=$58.58; "
    "retest 9 Dec, 7 Dec $58.94, 5 Dec $53.02. "
    "10 Dec 00:00 UTC rollover; below $58.58 to $57.12, over $61.26 voids."
)


def output_dir():
    """Resolve the output directory: MAKEFUN_OUTPUT_DIR, /output, or here."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.dirname(os.path.abspath(__file__))


def main():
    if not 1 <= len(ENTRY) <= 180:
        sys.exit("entry line must be 1-180 characters")
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    try:
        shutil.move(tmp, target)
    except shutil.SameFileError:
        os.remove(tmp)
    if os.path.getsize(target) == 0:
        sys.exit("entry.txt is empty")
    return 0


if __name__ == "__main__":
    sys.exit(main())
