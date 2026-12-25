#!/usr/bin/env python3
"""Proud Cat, Obvious Crime Scene — wordless picture entry.

Copies the bundled entry.png (a smug orange tabby sitting proudly beside
an overturned flowerpot, soil, paw prints and a leaf stuck on its head)
to /output/entry.png for the make.fun judge. Falls back to a local
output/ directory when /output is not writable (local testing).
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate cap
MAX_DIM = 1024         # gate cap per side
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(data):
    """Return (width, height) parsed from the PNG IHDR chunk."""
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE):
        raise ValueError("not a PNG file (bad signature)")
    if data[12:16] != b"IHDR":
        raise ValueError("PNG is missing its IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def validate(data):
    """Assert the image satisfies the competition gate."""
    assert 0 < len(data) <= MAX_BYTES, f"entry.png is {len(data)} bytes, over the 1 MiB cap"
    width, height = png_dimensions(data)
    assert 0 < width <= MAX_DIM and 0 < height <= MAX_DIM, (
        f"entry.png is {width}x{height}, over the {MAX_DIM}x{MAX_DIM} cap"
    )
    # A whole PNG ends with the 12-byte IEND chunk (length 0 + type + CRC);
    # anything after it, or a missing IEND, means a truncated/corrupt file.
    assert data.endswith(b"\x00\x00\x00\x00IEND\xaeB`\x82"), (
        "PNG is truncated or has trailing bytes (bad IEND chunk)"
    )
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as fh:
        data = fh.read()
    width, height = validate(data)

    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        if not os.access(out_dir, os.W_OK):
            raise OSError("/output is not writable")
    except OSError:
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)

    dest = os.path.join(out_dir, "entry.png")
    # Write atomically via a temp file in the same directory, so a judge
    # run can never observe a half-copied entry.png.
    tmp = dest + ".tmp"
    shutil.copyfile(source, tmp)
    os.replace(tmp, dest)

    with open(dest, "rb") as fh:
        written = fh.read()
    assert written == data, "written entry.png differs from the bundled image"
    print(f"wrote {dest}: {width}x{height} PNG, {len(written)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
