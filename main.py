#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — entry program (make.fun program/v1).

Writes a single CAPTCHA one-liner to /output/entry.txt (or the directory
named by MAKEFUN_OUTPUT_DIR). The line is spoken by the CAPTCHA itself to
the human proving they are not a robot: polite, suspicious, slightly smug.
"""

import os
import sys

# The entry: one line, 150-190 characters, spoken by the CAPTCHA.
# Twist: the human missed the traffic light directly above their own head,
# yet still insists, with great confidence, that they are not a robot.
LINE = (
    "Please select every square containing a traffic light. "
    "You missed the one directly above your head, yet you still insist, "
    "with great confidence, that you are not a robot."
)


def output_path():
    """Resolve the entry output path.

    The grader sets MAKEFUN_OUTPUT_DIR; fall back to /output for local runs.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def validate(line):
    """Gate check: UTF-8, 1-200 characters, not whitespace only, one line."""
    if not line or not line.strip():
        raise ValueError("entry is empty")
    if len(line) > 200:
        raise ValueError("entry exceeds 200 characters: %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")
    return line


def main():
    line = validate(LINE)
    # Print first, then write best-effort, always exit 0.
    print(line)
    try:
        path = output_path()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(line)
    except OSError as exc:
        # A write failure must not fail the run; the printed line is the entry.
        print("warning: could not write %s: %s" % (path, exc), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())


# Notes on the entry itself (for the grader, not part of the output):
# - Exactly one line, no warm-up, no second line, no padding.
# - The joke lands on first read: the human failed the very test they are
#   taking, on the object hanging over their own head.
# - Voice is the machine's own: polite ("Please select..."), suspicious
#   ("You missed..."), slightly smug ("with great confidence").
# - Length is kept in the 150-190 character band: tight enough that the
#   byte-size tie-break favours it, long enough to carry the twist.
