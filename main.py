"""Write the entry picture to /output/entry.png.

The picture: a tiny earnest kitchen robot, dusted in flour with a flour
handprint on its cheek, standing on tiptoe on a stool and proudly holding
a hilariously lopsided sourdough loaf above its head like a trophy. The
loaf leans like a tower on one side and droops flat on the other, so the
proud bearing and the wonky loaf land as one comic idea at first glance.

The image ships in this repository as entry.jpg (1024x1024). This program
copies it to the output directory as entry.png; the gate accepts a whole
PNG or JPEG of at most 1 MiB at 1024 by 1024 pixels. Outside the grader,
MAKEFUN_OUTPUT_DIR stands in for /output.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576  # the gate's 1 MiB cap
EXPECTED = (1024, 1024)


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def jpeg_size(path: str) -> tuple[int, int]:
    """Read (width, height) from a JPEG's start-of-frame segment."""
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:2] != b"\xff\xd8":
        raise ValueError("entry image is not a JPEG")
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2 carry the frame size
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + length
    raise ValueError("no JPEG frame segment found")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if not os.path.isfile(source):
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        print(f"entry image is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    dims = jpeg_size(source)
    if dims != EXPECTED:
        print(f"entry image is {dims[0]}x{dims[1]}, gate wants 1024x1024", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    shutil.copyfile(source, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
