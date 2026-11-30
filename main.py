#!/usr/bin/env python3
"""Place the committed front page where the grader expects it.

The picture is drawn by the program that lives outside this repository.
This entrypoint only copies the committed entry.png into the output
directory and checks the copy byte for byte, so a second run always
yields the same file.
"""

import argparse
import hashlib
import os
import shutil
import sys


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(
        description="Copy entry.png into the output directory.")
    parser.add_argument(
        "--output",
        default=None,
        help="Destination file. Default: $MAKEFUN_OUTPUT_DIR/entry.png.",
    )
    args = parser.parse_args()

    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1

    if args.output:
        destination = os.path.abspath(args.output)
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        destination = os.path.join(out_dir, "entry.png")
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(source, destination)
    if _sha256(source) != _sha256(destination):
        print("copy failed: output does not match entry.png", file=sys.stderr)
        return 1
    print(destination)
    print(_sha256(destination))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
