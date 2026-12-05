#!/usr/bin/env python3
"""The World on One Day -- Friday 4 December 2026.

Entrypoint: copy the pre-rendered newspaper image (entry.png, next to
this file) into the grader's output directory. Standard library only.
Never writes inside the repository.
"""

import hashlib
import os
import shutil
import sys

SOURCE_NAME = "entry.png"
EXPECTED_SIZE = 977823


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        print("missing " + source, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(here), "news-image-20261204-output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, SOURCE_NAME)
    shutil.copyfile(source, dest)
    got = os.path.getsize(dest)
    if got != EXPECTED_SIZE:
        print("size mismatch: copied %d bytes, expected %d" % (got, EXPECTED_SIZE), file=sys.stderr)
        return 1
    digest = hashlib.sha256()
    with open(dest, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    print("wrote %s (%d bytes, sha256 %s)" % (dest, got, digest.hexdigest()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
