"""The Comment Above the Code.

One line, left above fragile production code. The program emits it
unchanged: once to the entry file the grader reads, once to stdout.
"""

import os
import sys

# The line is kept in three spoken fragments so the warning, the
# incident, and the confession stay in the order a developer would
# have written them on the day it happened.
FRAGMENTS = (
    "Do not reorder these two lines: ",
    "last time someone did, payroll ran twice. ",
    "That someone was me.",
)

MAX_CHARS = 200


def build_line():
    """Join the fragments into the single comment line."""
    line = "".join(FRAGMENTS)
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError("entry line exceeds %d characters" % MAX_CHARS)
    return line


def emit(line):
    """Write the line to the entry file and echo it to stdout."""
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    sys.stdout.write(line + "\n")


if __name__ == "__main__":
    emit(build_line())
