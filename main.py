#!/usr/bin/env python3
"""Write one toddler bedtime-negotiation line to the entry file.

The joke is built from three spoken beats -- the toddler's claim of
innocence, the stuffed bunny taking the blame, and the visual plea --
then checked against the contest gate before anything is written.
"""

import os
import sys

# Spoken beats, in the order a small negotiator would deploy them.
BEATS = (
    "I'm ready for bed, Mama",
    "it's Bunny who needs one more story",
    "look, he's doing his please face.",
)

MAX_CHARS = 120


def compose() -> str:
    """Join the beats into a single spoken line."""
    return " — ".join((BEATS[0], ", ".join(BEATS[1:])))


def check_gate(line: str) -> None:
    """Fail loudly rather than write an entry the gate would refuse."""
    if not line.strip():
        raise ValueError("entry is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARS}")
    if len(line.split()) < 5:
        raise ValueError("entry is too short to land a joke")


def main(argv: list[str]) -> int:
    destination = argv[1] if len(argv) > 1 else "/output/entry.txt"
    line = compose()
    check_gate(line)
    parent = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent, exist_ok=True)
    # Write bytes directly so every run produces identical output.
    with open(destination, "wb") as handle:
        handle.write(line.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
