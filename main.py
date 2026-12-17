#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

Writes the pre-rendered 1024x1024 picture to /output/entry.png.
Stdlib only: the grading sandbox installs nothing, so this entrypoint
simply copies the shipped entry.png (rendered locally by draw.py).
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
