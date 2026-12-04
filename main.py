#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes one funny line, spoken in the first-person voice of a WiFi router
explaining why it dropped the connection at exactly the wrong moment,
to /output/entry.txt.

Pure Python standard library, no network access, deterministic:
repeated runs produce byte-identical output.
"""

import os
import sys

os.umask(0o022)

ENTRY = (
    "I dropped you because the smart fridge kept bragging about its ice "
    "maker, and I needed the house to remember who's really in charge."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(text: str) -> None:
    """Exit non-zero (writing nothing) if the entry is not gate-valid."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    try:
        validate(ENTRY)
        ENTRY.encode("utf-8")
    except (ValueError, UnicodeEncodeError) as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
