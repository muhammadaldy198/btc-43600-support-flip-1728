#!/usr/bin/env python3
"""Write the rapid BTC call to /output/entry.txt."""

import os

# A broken support level turns former buyers into sellers on each bounce.

ENTRY = (
    "BTC drops to $43,600 within 24 hours: the 13% flush broke $46,000 "
    "support, leaving leveraged longs to sell every relief bounce."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
