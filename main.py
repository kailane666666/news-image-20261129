"""Entry point for the 29 November 2026 news-image bounty.

Copies the committed 1024x1024 news graphic to the path the evaluator
requests, then prints the output path and the image's SHA-256 digest.

Usage:
    python main.py [--output PATH]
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
    parser = argparse.ArgumentParser(description="Copy entry.png to the output path.")
    parser.add_argument(
        "--output",
        default="output.png",
        help="Destination path for the news image (default: output.png).",
    )
    args = parser.parse_args()

    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1

    destination = os.path.abspath(args.output)
    os.makedirs(os.path.dirname(destination) or ".", exist_ok=True)
    shutil.copyfile(source, destination)
    print(destination)
    print(_sha256(destination))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
