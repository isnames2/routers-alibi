#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes one funny line, spoken in the first-person voice of a WiFi router
explaining why it dropped the connection at exactly the wrong moment,
to /output/entry.txt.

Gate rules (enforced by validate() before anything is written):
  * the entry is a non-empty string of 1-140 characters;
  * it is a single line: no line breaks, no other control characters,
    and no non-printable characters;
  * it has no leading or trailing whitespace;
  * it is valid UTF-8.

If any rule fails, the program prints the reason to stderr, exits
non-zero, and writes nothing — a bad entry can never reach the output
file. On success it writes exactly the ENTRY constant to
/output/entry.txt (UTF-8, LF newline, mode 0644).

Pure Python standard library, no network access, deterministic:
the output is fixed by the ENTRY constant and the write path, so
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
    # Reject any remaining control character (e.g. tab, bell, escape).
    for ch in text:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError(
                f"entry contains control character U+{ord(ch):04X}"
            )
    # Reject non-printable characters (e.g. zero-width or format marks).
    for ch in text:
        if not ch.isprintable():
            raise ValueError(
                f"entry contains non-printable character U+{ord(ch):04X}"
            )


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
