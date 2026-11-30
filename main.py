#!/usr/bin/env python3
"""Cutest Dog Picture Showdown entry: the peekaboo puppy.

Copies the bundled portrait (entry.png beside this script, JPEG bytes,
1024x1024) to the make.fun output directory as entry.png.
Python standard library only; no network, no randomness.
"""

import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Return (width, height) from a JPEG's first SOF segment."""
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        seg_len = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + seg_len
    raise ValueError("no JPEG size segment found")


def check_gate(path: Path) -> None:
    """Mirror the competition gate: whole JPEG/PNG, size and pixel caps."""
    data = path.read_bytes()
    assert 0 < len(data) <= MAX_BYTES, f"size {len(data)} over cap"
    if data[:2] == b"\xff\xd8":
        assert data[-2:] == b"\xff\xd9", "truncated JPEG"
        width, height = jpeg_size(data)
    elif data[:8] == b"\x89PNG\r\n\x1a\n":
        width, height = struct.unpack(">II", data[16:24])
    else:
        raise ValueError("not a JPEG or PNG")
    assert width <= MAX_DIM and height <= MAX_DIM, f"{width}x{height} over cap"


check_gate(SRC)
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SRC, out_dir / "entry.png")
check_gate(out_dir / "entry.png")
print(f"wrote {out_dir / 'entry.png'}")
