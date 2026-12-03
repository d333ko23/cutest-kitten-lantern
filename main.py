# Entry program for the make.fun "Cutest Kitten Picture Showdown" bounty
# (u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115).
#
# The finished cat picture is stored next to this file as entry.jpg
# (1024x1024 JPEG). This program places an exact copy of it at the
# location the harness expects (/output/entry.png), so the judged
# bytes are always the same image.
#
# Standard library only; no network.
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
TARGET = os.path.join(OUT_DIR, "entry.png")


def read_source() -> bytes:
    """Read the bundled picture and sanity-check it is a whole JPEG."""
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    if len(data) < 4 or data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise ValueError("entry.jpg is not a complete JPEG (bad SOI/EOI markers)")
    if len(data) > 1024 * 1024:
        raise ValueError(f"entry.jpg is {len(data)} bytes, over the 1 MiB limit")
    return data


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"entry.jpg not found next to main.py ({SOURCE})", file=sys.stderr)
        return 1
    try:
        data = read_source()
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    # Write via a temp file in the same directory, then rename, so the
    # harness never sees a half-written picture.
    tmp = TARGET + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.replace(tmp, TARGET)
    dst_size = os.path.getsize(TARGET)
    if dst_size != len(data):
        print(f"incomplete copy: {TARGET} differs in size from {SOURCE}", file=sys.stderr)
        return 1
    print(f"wrote {TARGET} ({dst_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
