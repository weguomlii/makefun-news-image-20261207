#!/usr/bin/env python3
"""Deliver the finished front page for news-image-20261207.

The picture is already drawn: ``entry.png`` in this repository, made
at build time by ``generate_image.py`` with Pillow. All this program
does is copy it into the output directory the grader hands it.

That narrow job is deliberate. The grader runs Python 3.13 with the
standard library only — no Pillow, no network, nothing installed
first. Importing Pillow here would crash the graded run, so the
drawing step stays outside this file and the image ships rendered.

The copy is byte-for-byte, so running it twice gives identical
output. Before copying, the program sizes the picture and warns on
stderr if it breaks a rule (bigger than 1 MiB, wider than 1024 px on
a side, or not a PNG or JPEG at all). It copies anyway: refusing an
entry is the gate's job.

To check it locally:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
MAX_EDGE = 1_024

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
JPEG_SIGNATURE = b"\xff\xd8"


def png_size(blob):
    """Return (width, height) for a PNG byte string, else None."""
    if len(blob) < 24:
        return None
    if blob[:8] != PNG_SIGNATURE or blob[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", blob[16:24])
    return width, height


def jpeg_size(blob):
    """Return (width, height) for a JPEG byte string, else None."""
    if len(blob) < 4 or blob[:2] != JPEG_SIGNATURE:
        return None
    cursor = 2
    while cursor + 9 <= len(blob):
        if blob[cursor] != 0xFF:
            return None
        code = blob[cursor + 1]
        if code == 0xFF:
            cursor += 1
            continue
        if code in (0xD8, 0xD9):
            return None
        if code == 0xDA:
            return None
        if code == 0x01 or 0xD0 <= code <= 0xD7:
            # Standalone markers carry no length field, so step past
            # the two marker bytes instead of reading a span.
            cursor += 2
            continue
        (span,) = struct.unpack(">H", blob[cursor + 2:cursor + 4])
        if 0xC0 <= code <= 0xCF and code not in (0xC4, 0xC8, 0xCC):
            height, width = struct.unpack(">HH", blob[cursor + 5:cursor + 9])
            return width, height
        cursor += 2 + span
    return None


def image_size(path):
    """(width, height) of the PNG or JPEG at path, else None."""
    data = Path(path).read_bytes()[: 4 * 1024 * 1024]
    return png_size(data) or jpeg_size(data)


def problems(path):
    """List the size rules the picture at path breaks, if any."""
    blob_size = Path(path).stat().st_size
    dims = image_size(path)
    name = Path(path).name
    found = []
    if blob_size > MAX_BYTES:
        found.append(
            "%s is %s bytes, over the %s-byte cap"
            % (name, f"{blob_size:,}", f"{MAX_BYTES:,}")
        )
    if dims is None:
        found.append("%s is not a PNG or JPEG this program can measure" % name)
    else:
        wide, tall = dims
        if wide > MAX_EDGE or tall > MAX_EDGE:
            found.append(
                "%s is %sx%s pixels, over the %sx%s cap"
                % (name, wide, tall, MAX_EDGE, MAX_EDGE)
            )
        if wide < 1 or tall < 1:
            found.append("%s measures %sx%s pixels" % (name, wide, tall))
    if not found:
        return []
    detail = (
        f"{blob_size:,} bytes"
        if dims is None
        else f"{blob_size:,} bytes, {dims[0]}x{dims[1]} pixels"
    )
    lines = [
        "warning: copying %s (%s) although the gate refuses it:" % (name, detail)
    ]
    lines += ["  " + item for item in found]
    return lines


def main():
    folder = Path(__file__).resolve().parent
    picture = folder / "entry.png"
    if not picture.exists():
        print("error: entry.png is missing beside main.py", file=sys.stderr)
        raise SystemExit(1)
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    for line in problems(picture):
        print(line, file=sys.stderr)
    target = destination / "entry.png"
    shutil.copyfile(picture, target)
    print("wrote %s (%s bytes)" % (target, f"{target.stat().st_size:,}"))


if __name__ == "__main__":
    main()
