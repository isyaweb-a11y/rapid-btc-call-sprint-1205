"""Rapid BTC Call Sprint entry.

Writes one short line on where Bitcoin goes next to
/output/entry.txt. Standard library only.
"""

import os

CALL = (
    "BTC next: relief bounce to $47,800 after the liquidation "
    "flush; losing $42,500 breaks it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL + "\n")


if __name__ == "__main__":
    main()
