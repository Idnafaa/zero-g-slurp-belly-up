#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Zero-G Slurp, Belly Up — deliver the corgi picture to the harness.

picture.png (1024x1024) sits beside this script: a corgi astronaut
floating belly-up by a round window over Earth, chopsticks in one
paw, a ribbon of ramen drifting from the cup straight to its tongue.
Running this program copies that picture to entry.png in the output
folder, after checking it fits the size gate.
"""

import os
import shutil
import sys

GATE_BYTES = 1_048_576  # entry.png must be at most 1 MiB


def locate_picture():
    """Find picture.png next to this file, falling back to the cwd."""
    beside = os.path.dirname(os.path.abspath(__file__))
    for folder in (beside, os.getcwd()):
        path = os.path.join(folder, "picture.png")
        if os.path.isfile(path):
            return path
    raise FileNotFoundError("picture.png is missing beside main.py")


def output_folder():
    """Pick the harness output dir, with a local fallback."""
    folder = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.path.join(os.getcwd(), "output")
        os.makedirs(folder, exist_ok=True)
    return folder


def main():
    source = locate_picture()
    size = os.path.getsize(source)
    if size > GATE_BYTES:
        raise ValueError(f"picture is {size} bytes, over the 1 MiB gate")
    target = os.path.join(output_folder(), "entry.png")
    shutil.copyfile(source, target)
    print(f"zero-g slurp delivered: {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
