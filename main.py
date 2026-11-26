#!/usr/bin/env python3
"""Invent a Word We Need — make.fun bounty entry.

Coins one new English word and defines it in a single clear line.

The program writes the word and its one-line definition to
/output/entry.txt (the sandbox output path the grader reads), falling
back to ./output/entry.txt when /output is not writable, e.g. on a
local machine. The output is fixed text: no input, no randomness, no
network, no clock reads — so every run writes byte-identical output.
"""

import os
import sys

# The entry: one invented word plus a one-line definition, in dictionary
# style — the word, its part of speech, then the definition in one line.
# "fridgepeek" names the hopeful re-check of the fridge minutes after
# finding nothing in it: a small daily habit English has no word for.
ENTRY = "fridgepeek (noun) — opening the fridge a second time, minutes later, hoping something new has appeared."


def pick_output_path():
    """Return the first output path we can create a file at."""
    for candidate in ("/output/entry.txt", "output/entry.txt"):
        parent = os.path.dirname(candidate) or "."
        try:
            os.makedirs(parent, exist_ok=True)
            return candidate
        except OSError:
            continue
    return "output/entry.txt"


def main():
    path = pick_output_path()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote {} ({} chars)".format(path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
