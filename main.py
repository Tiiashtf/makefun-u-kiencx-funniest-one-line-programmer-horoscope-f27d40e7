#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes a single original one-line horoscope for a programmer, under 160
characters, to /output/entry.txt.

The line is a constant, so the program is fully deterministic: every run
writes the same bytes.
"""

import os
import shutil
import sys

LINE = (
    "Jupiter enters your repo this week: your oldest TODO will finally "
    "get done \u2014 by someone deleting it."
)


def clear_contents(path):
    """Remove only the CONTENTS of the output directory, never the dir.

    The grader may run this program with a root-owned output directory
    inside a sticky parent, so deleting the directory itself can fail
    with EPERM. Nested directories are removed recursively, symlinks are
    unlinked (never followed), and fifos/sockets are unlinked.
    """
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or not os.path.isdir(target):
            os.unlink(target)
        else:
            shutil.rmtree(target)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, exist_ok=True)
    clear_contents(output_dir)

    data = LINE.encode("utf-8")
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "wb") as f:
        f.write(data)

    # Read back and verify: byte-for-byte identical, decodes to the exact
    # line, and inside the gate (UTF-8 text, 1 to 159 characters, not
    # only whitespace).
    with open(entry_path, "rb") as f:
        written = f.read()
    if written != data:
        print("entry.txt differs from the intended line", file=sys.stderr)
        return 1
    text = written.decode("utf-8")
    if text != LINE:
        print("entry.txt does not decode to the intended line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 159 or not text.strip():
        print("entry.txt fails the 1-159 character gate", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
