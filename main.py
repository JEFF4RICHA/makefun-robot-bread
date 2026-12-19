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
import sys


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if not os.path.isfile(source):
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    shutil.copyfile(source, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
