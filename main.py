#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — one dry changelog line.

Writes a single patch note for Planet Earth v2.0 to /output/entry.txt:
a known issue the planet still carries, reported with a straight
engineer's face. Standard library only, deterministic, no network.
"""

import os
import sys

# The entry: one line, 129 characters, well inside the 1-180 gate.
# A known issue, not a fix: the dryer keeps eating socks and the team
# has given up pretending otherwise. Straight face, no punchline setup.
ENTRY = (
    'Known issue: socks still vanish in the dryer. Engineering has marked '
    'this "working as intended" and closed the ticket as wontfix.'
)

MAX_CHARS = 180


def validate(line: str) -> None:
    """Refuse anything that would fail the gate before writing it."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    # Read it back and confirm the file holds exactly the entry.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY + "\n":
        raise ValueError("round-trip check failed: file differs from entry")
    print("wrote %d characters to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
