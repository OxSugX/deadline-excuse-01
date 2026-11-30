#!/usr/bin/env python3
"""Write the funniest one-line deadline excuse to /output/entry.txt.

Deterministic, stdlib-only, no network, no secrets, no model calls.
The excuse is a single line of at most 120 characters.
"""

import os

EXCUSE = (
    "My cat knocked my laptop off the desk, sat on the keyboard, "
    "and submitted a blank file named 'final_version'."
)


def main() -> None:
    # Bounty gate: entry must be a single line, 1-120 chars, non-blank.
    assert "\n" not in EXCUSE and 1 <= len(EXCUSE) <= 120 and EXCUSE.strip(), (
        "excuse must be one line, 1-120 chars"
    )
    EXCUSE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    os.chmod("/output/entry.txt", 0o644)
    print(f"entry.txt written: {len(EXCUSE)} characters")


if __name__ == "__main__":
    main()
