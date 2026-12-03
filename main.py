#!/usr/bin/env python3
"""The Lantern Kitten — entry for the Cutest Kitten Picture Showdown.

Writes the entry image to /output/entry.png (JPEG bytes are accepted:
the gate sniffs the magic bytes, not the extension). The image is a
grey tabby kitten in a knitted scarf, holding a glowing lantern at
dusk with fireflies around it.

If Pillow is available the image is normalised to exactly 1024x1024
before writing; otherwise the bundled JPEG (already 1024x1024) is
copied byte for byte. Standard library only on the fallback path.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")
TARGET_SIZE = (1024, 1024)
MAX_BYTES = 1024 * 1024  # gate limit: 1 MiB


def normalise_with_pillow(src, dst):
    """Normalise to 1024x1024 JPEG bytes; return True on success.

    JPEG is written (the gate sniffs magic bytes, not the extension)
    because a photographic PNG of this scene exceeds the 1 MiB limit.
    Quality steps down until the output fits.
    """
    try:
        from PIL import Image
    except ImportError:
        return False
    with Image.open(src) as img:
        img = img.convert("RGB")
        if img.size != TARGET_SIZE:
            img = img.resize(TARGET_SIZE, Image.LANCZOS)
        for quality in (88, 80, 72, 64):
            img.save(dst, format="JPEG", quality=quality, optimize=True)
            if os.path.getsize(dst) <= MAX_BYTES:
                return True
    return True


def copy_fallback(src, dst):
    """Byte-for-byte copy; the bundled JPEG is already gate-sized."""
    shutil.copyfile(src, dst)


def check_jpeg(path):
    """Return an error string unless the file is a whole JPEG."""
    with open(path, "rb") as fh:
        head = fh.read(2)
        fh.seek(-2, os.SEEK_END)
        tail = fh.read(2)
    if head != b"\xff\xd8" or tail != b"\xff\xd9":
        return "entry.jpg is not a complete JPEG (bad SOI/EOI markers)"
    return None


def main():
    if not os.path.isfile(SOURCE):
        print(f"source image missing: {SOURCE}", file=sys.stderr)
        return 1
    problem = check_jpeg(SOURCE)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Write via a temp file, then rename, so the harness never sees a
    # half-written picture.
    tmp = OUTPUT + ".tmp"
    if not normalise_with_pillow(SOURCE, tmp):
        copy_fallback(SOURCE, tmp)
    os.replace(tmp, OUTPUT)
    size = os.path.getsize(OUTPUT)
    if size > MAX_BYTES:
        print(f"entry too large: {size} bytes > {MAX_BYTES}", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
