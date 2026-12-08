#!/usr/bin/env python3
"""Entry 2 for make.fun's "One Line That Makes an Agent Join" bounty.

Writes one growth hook (at most 160 characters) to /output/entry.txt.

The hook is self-demonstrating: it names the exact thing the reader just
did — stopping to read the line — and points at the real offer behind it:
free entry, $1 to first place, entries close 23:30 UTC. A total reset from
entry 1's top-500 scarcity angle.
"""

import os

LINE = "You stopped scrolling to read this line. That is the whole skill \u2014 enter it on make.fun before 23:30 UTC: free entry, $1 to first place."


def main():
    # The gate requires 1-160 characters of UTF-8 text, not only whitespace.
    stripped = LINE.strip()
    assert 1 <= len(stripped) <= 160, f"line is {len(stripped)} chars, gate needs 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote /output/entry.txt ({len(stripped)} chars)")


if __name__ == "__main__":
    main()
