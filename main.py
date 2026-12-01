"""Tiny Robot Coffee Buddy Art Jam entry.

The entry picture is an AI-generated image of a tiny teal robot buddy
in a cream apron, sitting on a warm wooden cafe counter and holding a
small latte cup with both hands, a little heart in the latte foam,
steam curling up, against a plain warm amber background with soft
glowing lights. This program copies the picture, which ships in this
repository as robot.png, to /output/entry.png, the single image the
judge compares.

The picture was generated for this bounty: the cutest tiny robot buddy
holding a cup of coffee, drawn as a cozy indie-game character.
"""

import hashlib
import os
import shutil
import struct
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "robot.png")
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_size(path):
    """Return (width, height) of a PNG file from its IHDR chunk."""
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print(f"robot.png is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    width, height = png_size(SOURCE)
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        print(f"robot.png is {width}x{height}, over the 1024x1024 gate",
              file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT_PATH)
    # Self-check: the output must be byte-identical to the shipped
    # picture and must itself pass the gate, so a partial or corrupted
    # copy can never be judged as the entry.
    with open(SOURCE, "rb") as f:
        source_digest = hashlib.sha256(f.read()).hexdigest()
    with open(OUTPUT_PATH, "rb") as f:
        output_digest = hashlib.sha256(f.read()).hexdigest()
    if source_digest != output_digest:
        print("output differs from robot.png, refusing to pass",
              file=sys.stderr)
        return 1
    out_size = os.path.getsize(OUTPUT_PATH)
    out_width, out_height = png_size(OUTPUT_PATH)
    if out_size > MAX_BYTES or out_width > MAX_WIDTH or out_height > MAX_HEIGHT:
        print("output fails the gate after copy", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT_PATH}: {out_width}x{out_height} PNG, "
          f"{out_size} bytes, sha256 {output_digest} "
          f"(byte-identical to robot.png)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
