#!/usr/bin/env python3
"""make.fun entry: The Funniest Excuse for Skipping a Meeting.

A deterministic, standard-library-only program. It writes a single line --
the funniest excuse for skipping a meeting -- to ``entry.txt`` in the
output directory (``MAKEFUN_OUTPUT_DIR`` when set, else ``/output``).

The line is fixed in this file: no randomness, no network, no files read.
It is 128 characters, inside the competition gate of 1 to 140 characters.
"""

import os
import sys

# The entry: one line, deadpan, specific, and plausibly something a person
# would actually say to get out of a meeting.
EXCUSE = (
    "Sorry, I have to skip \u2014 my neighbor's parrot learned to say "
    "'per my last email' and now I have to attend its performance review."
)


def main() -> int:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, not only white space. Refuse to write a bad line.
    if not 1 <= len(EXCUSE) <= 140 or not EXCUSE.strip():
        print("entry fails the 1-140 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
