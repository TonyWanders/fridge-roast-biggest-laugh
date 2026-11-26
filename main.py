#!/usr/bin/env python3
"""Write one line roasting a smart fridge to /output/entry.txt.

Deterministic: no network, no clock, no randomness. The entry is a fixed
string. The program writes it to the path given as the first argument,
or $OUTPUT_PATH, or /output/entry.txt by default, prints exactly the
one line to stdout, and enforces the competition gate: 1 to 200
characters, not only white space.
"""

import os
import sys
from pathlib import Path

ENTRY = 'My smart fridge scanned the milk, declared it past its prime, and locked the door until I apologise to the yoghurt.'

MIN_CHARS = 1
MAX_CHARS = 200
DEFAULT_PATH = "/output/entry.txt"


def resolve_output_path() -> Path:
    """Pick the output path: argv[1], then $OUTPUT_PATH, then the default."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        return Path(env_path)
    return Path(DEFAULT_PATH)


def validate(text: str) -> None:
    """Enforce the competition gate: 1 to 200 characters, not only white space."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, outside {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("entry is only white space")


def write_entry(text: str, path: Path) -> None:
    """Write the entry exactly as given, creating parent dirs if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    os.chmod(path, 0o644)


def main() -> None:
    validate(ENTRY)
    write_entry(ENTRY, resolve_output_path())
    print(ENTRY)


if __name__ == "__main__":
    main()
