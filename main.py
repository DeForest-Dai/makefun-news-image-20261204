#!/usr/bin/env python3
"""Entry point for the 4 December 2026 news-image bounty.

The page is painted ahead of time by draw.py and committed as
entry.png. This launcher only copies those finished bytes into
the output folder (MAKEFUN_OUTPUT_DIR overrides /output), using
nothing but the standard library, so every grader run produces
exactly the same file.
"""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def output_dir():
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    return target


def main():
    data = SOURCE.read_bytes()
    (output_dir() / "entry.png").write_bytes(data)
    print("entry.png written: %d bytes" % len(data))


if __name__ == "__main__":
    main()
