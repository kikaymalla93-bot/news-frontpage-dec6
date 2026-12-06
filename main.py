#!/usr/bin/env python3
"""Entrypoint: write the front-page image to /output/entry.png.

Renders the page with render_image.py (PIL only, no network) and
copies the result to /output/entry.png.
"""
import hashlib
import os
import shutil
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
    img = render_image.build()
    local = os.path.join(HERE, "entry.png")
    img.save(local, "PNG", optimize=True)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(local, "/output/entry.png")
    size = os.path.getsize("/output/entry.png")
    assert img.size == (1024, 1024), img.size
    assert size <= MAX_BYTES, size
    # Re-open the written file: the gate reads the file, not memory.
    from PIL import Image
    with Image.open("/output/entry.png") as check:
        assert check.format == "PNG", check.format
        assert check.size == (1024, 1024), check.size
    print("/output/entry.png", img.size, size, "bytes",
          "sha256", sha256("/output/entry.png"))


if __name__ == "__main__":
    main()
