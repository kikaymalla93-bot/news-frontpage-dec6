#!/usr/bin/env python3
"""Entrypoint: write the front-page image to the output folder.

Renders the page with render_image.py (PIL only, no network) and
writes the result straight to MAKEFUN_OUTPUT_DIR (default /output).
Nothing is written next to this file: the repository is read-only
when graded, so saving beside the script would fail there.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import render_image

MAX_BYTES = 1_048_576


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    img = render_image.build()
    img.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    assert img.size == (1024, 1024), img.size
    assert size <= MAX_BYTES, size
    # Re-open the written file: the gate reads the file, not memory.
    from PIL import Image
    with Image.open(out) as check:
        assert check.format == "PNG", check.format
        assert check.size == (1024, 1024), check.size
    print(out, img.size, size, "bytes",
          "sha256", sha256(out))


if __name__ == "__main__":
    main()
