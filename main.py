#!/usr/bin/env python3
"""Copy the shipped entry image to /output/entry.png."""
import os
import shutil
import struct

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = "/output/entry.png"


def validate(path):
    size = os.path.getsize(path)
    assert 0 < size < 1024 * 1024, f"entry.png must be under 1 MiB, got {size}"
    with open(path, "rb") as fh:
        header = fh.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    width, height = struct.unpack(">II", header[16:24])
    assert (width, height) == (1024, 1024), f"expected 1024x1024, got {width}x{height}"
    return size, width, height


def main():
    validate(SRC)
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    size, width, height = validate(DST)
    assert size == os.path.getsize(SRC)
    print(f"wrote {DST} ({size} bytes, {width}x{height})")


if __name__ == "__main__":
    main()
