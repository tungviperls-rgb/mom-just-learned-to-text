#!/usr/bin/env python3
"""Mom's very first text, delivered exactly as she typed it (slowly)."""

import os
import stat
from pathlib import Path

MOMS_FIRST_TEXT = "I typed this with one finger for 20 minutes. Your brother replied 'k' in two seconds. He is out of the will."
CHARACTER_LIMIT = 120


def check_the_texting_rules(message: str) -> None:
    """A first text still has to obey the family rules."""
    if not message or message != message.strip():
        raise ValueError("Blank text, or stray spaces at either end from a shaky thumb")
    if "\n" in message or "\r" in message:
        raise ValueError("Mom sent more than one line; the group chat is not ready")
    if "\t" in message:
        raise ValueError("A tab snuck in, probably from leaning on the keyboard")
    if "  " in message:
        raise ValueError("Double space detected; one finger, one space")
    if len(message) > CHARACTER_LIMIT:
        raise ValueError(f"Too many characters: {len(message)} over {CHARACTER_LIMIT}")
    byte_count = len(message.encode("utf-8"))
    if byte_count > CHARACTER_LIMIT:
        raise ValueError(f"Too many UTF-8 bytes: {byte_count} over {CHARACTER_LIMIT}")


def deliver(message: str) -> Path:
    destination_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    destination_dir.mkdir(parents=True, exist_ok=True)
    entry_file = destination_dir / "entry.txt"
    entry_file.write_text(message + "\n", encoding="utf-8")
    os.chmod(entry_file, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return entry_file


def main() -> None:
    check_the_texting_rules(MOMS_FIRST_TEXT)
    deliver(MOMS_FIRST_TEXT)
    print(MOMS_FIRST_TEXT)


if __name__ == "__main__":
    main()
