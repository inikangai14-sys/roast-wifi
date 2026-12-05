#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single roast line (<=180 characters) to /output/entry.txt.
Deterministic: no network, no clock, no randomness. The line is a
literal constant, so every run produces byte-identical output.
"""

import os

ROAST = (
    "I restart my router more often than I call my mother "
    "\u2014 and only one of them ever picks up."
)


def main() -> None:
    text = ROAST
    assert 1 <= len(text) <= 180, f"roast is {len(text)} chars, must be 1-180"
    assert text.strip(), "roast must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Self-check: read the file back and prove it holds exactly the roast.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the roast"


if __name__ == "__main__":
    main()
