#!/usr/bin/env python3
"""Entry program: copy the committed entry.png to the output directory.

Standard library only. Honors MAKEFUN_OUTPUT_DIR, default /output.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print(f"missing committed image: {src}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"copied {os.path.getsize(dst)} bytes to {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
