#!/usr/bin/env python3
"""Write one line of plain text to /output/entry.txt.

One bold, checkable 2027 prediction: Bitcoin above $250,000 by December 2027, and an AI agent's on-chain wallet holding more BTC than MicroStrategy — a number, a date and a named holder a reader in 2027 can verify or falsify.

116 characters, inside the competition gate of 1-180 characters, plain
UTF-8 text, single line, no trailing newline. Python 3, standard library
only, no network.
"""

import os

LINE = """By December 2027 Bitcoin trades above $250,000, and an AI agent's on-chain wallet holds more BTC than MicroStrategy."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
