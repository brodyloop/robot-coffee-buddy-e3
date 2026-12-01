#!/usr/bin/env python3
"""Entry for the Tiny Robot Coffee Buddy Art Jam bounty on make.fun.

Stdlib-only runner: validates the artwork (robot.png) against the bounty
gate and copies it to /output/entry.png with a byte-identity self-check.

Gate: PNG signature, size <= 1 MiB, dimensions exactly 1024x1024
(parsed from the IHDR chunk with struct; width/height are big-endian
uint32 at bytes 16-24 of the file).
"""

import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    try:
        here = os.path.dirname(os.path.abspath(__file__))
    except NameError:  # exec'd without __file__ (e.g. the no-PIL test)
        here = os.getcwd()
    src = os.path.join(here, "robot.png")

    with open(src, "rb") as f:
        data = f.read()

    if data[:8] != PNG_SIGNATURE:
        print("FAIL: robot.png is not a PNG file", file=sys.stderr)
        return 1

    if len(data) > MAX_BYTES:
        print(
            "FAIL: robot.png is %d bytes, over the %d-byte limit"
            % (len(data), MAX_BYTES),
            file=sys.stderr,
        )
        return 1

    if len(data) < 33 or data[12:16] != b"IHDR":
        print("FAIL: robot.png has no IHDR chunk", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(
            "FAIL: robot.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT),
            file=sys.stderr,
        )
        return 1

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)

    with open(dst, "rb") as f:
        copied = f.read()
    if hashlib.sha256(copied).hexdigest() != hashlib.sha256(data).hexdigest():
        print("FAIL: /output/entry.png is not byte-identical to robot.png",
              file=sys.stderr)
        return 1

    print("OK: entry.png %dx%d %d bytes sha256=%s"
          % (width, height, len(data), hashlib.sha256(data).hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
