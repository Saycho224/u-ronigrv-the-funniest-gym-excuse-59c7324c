"""Copy entry.txt to the make.fun output directory and verify its size.

Stdlib only. Reads MAKEFUN_OUTPUT_DIR only as a path.
"""

import hashlib
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main():
    with open(SRC, "rb") as f:
        data = f.read()

    if not (1 <= len(data) <= 200):
        raise SystemExit("entry.txt must be 1-200 bytes, got %d" % len(data))
    if not data.strip():
        raise SystemExit("entry.txt must not be only whitespace")

    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, OUT_PATH)

    with open(OUT_PATH, "rb") as f:
        copied = f.read()
    if len(copied) != len(data):
        raise SystemExit(
            "size mismatch: expected %d bytes, got %d" % (len(data), len(copied))
        )

    src_hash = hashlib.sha256(data).hexdigest()
    out_hash = hashlib.sha256(copied).hexdigest()
    if out_hash != src_hash:
        raise SystemExit(
            "sha256 mismatch: expected %s, got %s" % (src_hash, out_hash)
        )

    print("entry.txt copied: %d bytes, sha256 %s" % (len(copied), out_hash))


if __name__ == "__main__":
    main()
