#!/usr/bin/env python3
"""News-image entry hand-in (Python 3.13, standard library only): copy the
front-page image beside this file to /output/entry.png and verify the copy
is byte-identical. The picture itself is drawn by make_image.py in this
repository; this program only hands it in.

Run locally with:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_SIDE = 1024


def jpeg_size(path):
    """Read width/height from a JPEG's first SOF marker (stdlib only)."""
    with open(path, "rb") as f:
        head = f.read(2)
        if head != b"\xff\xd8":
            raise ValueError("not a JPEG (first bytes are not SOI)")
        while True:
            marker = f.read(2)
            if len(marker) < 2 or marker[0] != 0xFF:
                raise ValueError("no SOF marker found")
            code = marker[1]
            if code in (0xC0, 0xC1, 0xC2):
                f.read(2)  # segment length
                f.read(1)  # sample precision
                height, width = struct.unpack(">HH", f.read(4))
                return width, height
            length = struct.unpack(">H", f.read(2))[0]
            f.seek(length - 2, 1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")

    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes (max {MAX_BYTES})", file=sys.stderr)
        return 1
    width, height = jpeg_size(src)
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"entry.png is {width}x{height} (max {MAX_SIDE}x{MAX_SIDE})", file=sys.stderr)
        return 1

    shutil.copyfile(src, dst)
    with open(src, "rb") as f:
        want = hashlib.sha256(f.read()).hexdigest()
    with open(dst, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    if want != got:
        print("copy is not byte-identical", file=sys.stderr)
        return 1
    print(f"entry.png copied ({size} bytes, {width}x{height}, sha256 {want[:12]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
