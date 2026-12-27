#!/usr/bin/env python3
"""Render the Cogno AI logo from COGNO_logo_spec.txt using only the stdlib.

Usage: python3 gen_cogno_logo.py [output.png]
The bitmap in the spec file is the single source of truth.
"""
import os
import re
import sys
import zlib
import struct
import hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = os.path.join(HERE, "COGNO_logo_spec.txt")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "cogno-logo.png")
EXPECT_SHA = "2b84e636a326982a4ea2adaf9ffac812e19e70cbfcdb2b80436f27ef7329646c"

CELL = 40
BLOCK = 39
SIZE = 320
COLORS = {
    "R": (255, 0, 0, 255),
    "G": (0, 255, 0, 255),
    "B": (0, 0, 255, 255),
}


def parse_bitmap(path):
    grid = {}
    in_bmp = False
    with open(path, encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if s.startswith("[bitmap]"):
                in_bmp = True
                continue
            if in_bmp and s.startswith("["):
                in_bmp = False
                continue
            if not in_bmp:
                continue
            m = re.match(r"\s*y(\d)\s+(.*)", line)
            if not m:
                continue
            y = int(m.group(1))
            for x0, tok in enumerate(m.group(2).split()):
                if tok in COLORS:
                    grid[(x0, y)] = tok
    return grid


def render(grid):
    buf = bytearray(SIZE * SIZE * 4)
    for i in range(0, len(buf), 4):
        buf[i + 3] = 255
    for (x0, y), tok in grid.items():
        top = (8 - y) * CELL
        left = x0 * CELL
        r, g, b, a = COLORS[tok]
        for yy in range(top, top + BLOCK):
            for xx in range(left, left + BLOCK):
                o = (yy * SIZE + xx) * 4
                buf[o:o + 4] = bytes((r, g, b, a))
    return bytes(buf)


def png_encode(rgba, w, h):
    def chunk(typ, data):
        c = typ + data
        return struct.pack(">I", len(data)) + c + struct.pack(">I", zlib.crc32(c) & 0xFFFFFFFF)

    sig = b"\x89PNG\r\n\x1a\n"
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)
    raw = bytearray()
    stride = w * 4
    for y in range(h):
        raw.append(0)
        raw += rgba[y * stride:(y + 1) * stride]
    return sig + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")


def main():
    grid = parse_bitmap(SPEC)
    assert len(grid) == 16, "expected 16 cells"
    rgba = render(grid)
    digest = hashlib.sha256(rgba).hexdigest()
    assert digest == EXPECT_SHA, "render mismatch: " + digest
    with open(OUT, "wb") as f:
        f.write(png_encode(rgba, SIZE, SIZE))
    print("cells=%d sha256=%s OK" % (len(grid), digest))
    print("wrote %s" % OUT)


if __name__ == "__main__":
    main()
