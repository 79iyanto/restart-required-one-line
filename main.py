"""Restart Required to Update — make.fun one-line entry.

The program writes a single honest popup line to /output/entry.txt.
"""

import os

ENTRY_TEXT = "Restart required: your 40 unsaved tabs will close now, your update will take 47 minutes, and your deadline was 10 minutes ago."


OUTPUT_DIRECTORY = "/output"


def entry_text() -> str:
    """Return the entry line exactly as written."""
    return ENTRY_TEXT


def write_entry(text: str) -> None:
    """Write one single-line entry to /output/entry.txt as UTF-8 text."""
    if "\n" in text:
        raise ValueError("entry must be a single line")
    os.makedirs(OUTPUT_DIRECTORY, exist_ok=True)
    with open(os.path.join(OUTPUT_DIRECTORY, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


def main() -> None:
    write_entry(entry_text())


if __name__ == "__main__":
    main()
