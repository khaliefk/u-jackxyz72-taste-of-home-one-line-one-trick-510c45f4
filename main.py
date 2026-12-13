#!/usr/bin/env python3
"""Write one home recipe line: a dish and the trick that makes it taste like home."""

import os

ENTRY = (
    "Mom's cinnamon rolls: pour half a cup of heavy cream over the risen "
    "rolls before baking, so they come out gooey, steaming, and swimming "
    "in caramel; Dad licks the pan and calls it quality control."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-empty line")
    ENTRY.encode("utf-8")  # gate requires UTF-8 text

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
