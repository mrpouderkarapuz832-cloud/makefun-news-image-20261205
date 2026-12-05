#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Sum up 5 December's world news in one image".

The finished front-page image ships beside this file as entry.png.
Running the program publishes that image to /output/entry.png.
The bytes never change from run to run: no clock, no randomness and
no network are involved, so two runs write identical output.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE_IMAGE = ROOT / "entry.png"
TARGET = Path("/output/entry.png")


def publish() -> int:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_bytes(SOURCE_IMAGE.read_bytes())
    print(f"published {TARGET} ({TARGET.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(publish())
