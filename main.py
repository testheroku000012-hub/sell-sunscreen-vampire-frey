"""Sell Sunscreen to a Vampire — entry writer.

Writes the one-line entry (135 characters, no trailing newline)
to /output/entry.txt.
"""

import os

ENTRY_TEXT = "SPF 5000 — the only reason you can do brunch at noon on a beach instead of bursting into a very expensive, very public pile of glitter."


def build_entry():
    """Return the exact one-line entry text."""
    return ENTRY_TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
