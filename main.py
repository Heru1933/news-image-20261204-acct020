"""The World on One Day - Friday 4 December 2026.

Reproduces entry.png (a 1024x1024 newspaper-style news image covering
42 stories from Friday 4 December 2026: newspaper layout, numbers strip,
UTC timeline and a Natural Earth world map).

Stdlib only. Copies the bundled entry.png to MAKEFUN_OUTPUT_DIR
(or, as a fallback, to a sibling folder outside this repository),
verifies the copy's size, and exits 0. Never writes inside the repo.
"""

import hashlib
import os
import shutil
import sys

EXPECTED_SIZE = 977823
EXPECTED_SHA256 = "6c62d54cc26bc9486e3aa97c7063364173871eaea55096b97f27ee5cb3b306a2"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        # Fallback: a sibling folder outside the repository.
        out_dir = os.path.join(os.path.dirname(here), "output-acct020")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    shutil.copyfile(src, dst)

    size = os.path.getsize(dst)
    if size != EXPECTED_SIZE:
        print("size mismatch: got %d, expected %d" % (size, EXPECTED_SIZE),
              file=sys.stderr)
        return 1

    digest = hashlib.sha256()
    with open(dst, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    if digest.hexdigest() != EXPECTED_SHA256:
        print("sha256 mismatch: got %s" % digest.hexdigest(),
              file=sys.stderr)
        return 1

    print("wrote %s (%d bytes, sha256 %s)" % (dst, size, digest.hexdigest()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
