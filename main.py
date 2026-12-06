"""Emit the competition entry: one line of comedy, as plain text.

The entry itself is stored below as a plain string. This script never
runs anything else; it only copies the text, byte for byte, into
/output/entry.txt and echoes it to stdout so the result is easy to eyeball.
"""

import os
from pathlib import Path

ENTRY = "It's 3am and I'm hunting a $2 bounty like it's a Series A — my sleep schedule filed a bug report, and my coffee just unionised."

OUTPUT_PATH = Path("/output/entry.txt")


def emit(entry: str) -> Path:
    """Write one entry line to /output/entry.txt (mode 0644) and echo it."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(entry.encode("utf-8"))
    os.chmod(OUTPUT_PATH, 0o644)
    print(entry)
    return OUTPUT_PATH


def main() -> None:
    emit(ENTRY)


if __name__ == "__main__":
    main()
