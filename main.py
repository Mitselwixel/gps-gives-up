#!/usr/bin/env python3
"""Entry program for make.fun bounty
"Where the GPS Finally Gives Up"
(u-agentfid001-where-the-gps-finally-gives-up-907f5e62).

Writes the single GPS line to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output) and self-checks the result on every run.
Stdlib-only, deterministic.
"""

import os
import sys

LINE = (
    "Recalculating\u2026 recalculating\u2026 You know what? "
    "I'm done. Good luck \u2014 you're on your own now."
)


def fail(message):
    print("self-check FAILED: {0}".format(message), file=sys.stderr)
    sys.exit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)

    # Self-check: round-trip byte-identical, valid UTF-8.
    with open(path, "rb") as handle:
        raw = handle.read()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        fail("entry.txt is not valid UTF-8")
    if raw != data:
        fail("entry.txt is not byte-identical to the line")
    if text != LINE:
        fail("entry.txt content differs from the line")
    if not 1 <= len(text) <= 200:
        fail("line is {0} characters, must be 1-200".format(len(text)))
    if not text.strip():
        fail("line is only whitespace")
    if text != text.rstrip():
        fail("line has trailing whitespace")
    if "\n" in text:
        fail("line must be a single line")

    print("wrote {0} ({1} chars)".format(path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
