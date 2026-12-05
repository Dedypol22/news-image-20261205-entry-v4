#!/usr/bin/env python3
"""Entry point for the news-image-20261205 v4 entry.

Standard library only. Copies the bundled entry.png (which sits beside
this file) to the destination: argv[1] if given, else
$MAKEFUN_OUTPUT_DIR/entry.png, else /output/entry.png. The source path
is resolved from this file's own directory, never from the working
directory, so the grader can run it from anywhere. Re-runs are
byte-identical because the PNG bytes are copied verbatim.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")

    if len(sys.argv) > 1:
        dest = sys.argv[1]
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        dest = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.png")
    else:
        dest = os.path.join("/output", "entry.png")

    dest_dir = os.path.dirname(os.path.abspath(dest))
    os.makedirs(dest_dir, exist_ok=True)
    shutil.copyfile(src, dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
