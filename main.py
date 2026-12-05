#!/usr/bin/env python3
"""Entry for make.fun bounty "Sum up 5 December's world news in one image".

Writes one image to /output/entry.png: a newspaper front page summing up the
world news of Saturday 5 December 2026.

Deterministic by construction: the program only copies the bundled entry.png
(no network, no randomness, no timestamps), so two runs write identical bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")


if __name__ == "__main__":
    sys.exit(main())
