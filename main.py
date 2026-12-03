# news-image-20261203 entry (Python 3.13, standard library only).
#
# The entry image is entry.png beside this file (a newspaper front page
# summing up the world's news of Thursday 3 December 2026, drawn by
# render.py from the source-checked stories it hard-codes). This program
# copies it to /output/entry.png. The rules allow exactly this: "the
# simplest entry is a repository holding the image and a one-line program
# that copies it there".
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
#
# Deterministic: a copy writes the same bytes every run, and the program
# performs no network access and reads nothing but entry.png.

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(head):
    """(width, height) of a PNG or JPEG from its first bytes, else None."""
    if len(head) >= 24 and head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
        w, h = struct.unpack(">II", head[16:24])
        return w, h
    if len(head) >= 3 and head[:3] == b"\xff\xd8\xff":
        at = 2
        while at + 9 <= len(head) and head[at] == 0xFF:
            m = head[at + 1]
            if m == 0xFF:
                at += 1
            elif m == 0x01 or 0xD0 <= m <= 0xD8:
                at += 2
            elif 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
                h, w = struct.unpack(">HH", head[at + 5:at + 9])
                return w, h
            elif m == 0xD9 or m == 0xDA:
                return None
            else:
                at += 2 + struct.unpack(">H", head[at + 2:at + 4])[0]
    return None


def picture_refusals(path):
    """Each gate limit the picture at `path` is past, one line each."""
    size = os.path.getsize(path)
    with open(path, "rb") as fh:
        head = fh.read(4 * 1024 * 1024)
    dims = picture_size(head)
    found = []
    if size > MAX_BYTES:
        found.append(f"picture cap: entry.png is {size:,} bytes (max {MAX_BYTES:,})")
    if dims is None:
        found.append("picture: entry.png is neither a PNG nor a JPEG whose size can be read")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        found.append(f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels (max {MAX_WIDTH}x{MAX_HEIGHT})")
    elif dims[0] < 1 or dims[1] < 1:
        found.append(f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels (min 1x1)")
    return found


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    problems = picture_refusals(SRC)
    if problems:
        print(f"main.py: copied entry.png, but the gate refuses it ({len(problems)} reason(s)):", file=sys.stderr)
        for line in problems:
            print(f"  {line}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
