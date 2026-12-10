#!/usr/bin/env python3
"""Write one original one-sentence office joke to /output/entry.txt.

Deterministic, standard library only, no network access.
"""

import os
import stat
from pathlib import Path

JOKE = (
    "I water the office plant every morning because at least one of us "
    "should get to grow at this company."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(joke: str) -> None:
    """Enforce the bounty gate: one sentence, one line, 1-199 characters."""
    if not 1 <= len(joke) <= 199:
        raise ValueError(f"joke must be 1-199 characters, got {len(joke)}")
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    if joke != joke.strip():
        raise ValueError("joke must not have leading or trailing whitespace")
    # Exactly one sentence-ending punctuation mark, at the very end.
    # (The joke deliberately contains no abbreviations such as "e.g.")
    enders = [char for char in joke if char in ".!?"]
    if len(enders) != 1 or joke[-1] not in ".!?":
        raise ValueError("joke must be exactly one sentence")


def main() -> None:
    validate(JOKE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(JOKE + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(JOKE)


if __name__ == "__main__":
    main()
