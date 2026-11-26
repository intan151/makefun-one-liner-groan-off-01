#!/usr/bin/env python3
"""The One-Liner Groan-Off — deterministic entry writer.

Writes a single original one-line dad joke to /output/entry.txt.
The joke turns on one pun: a router "dropping" the connection becomes
a comedian "dropping" the punchline, so the setup and the turn land
inside the same line with no wasted words.
"""
import os

ENTRY = "I asked my Wi-Fi for a joke, but it just kept dropping the punchline."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: output must equal the entry exactly.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY
    assert 1 <= len(ENTRY) <= 140
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY


if __name__ == "__main__":
    main()
