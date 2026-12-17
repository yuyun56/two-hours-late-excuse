#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse.

Writes one short text message (under 25 words) to /output/entry.txt:
the excuse fired off to a boss after waking up two hours late.
"""
import os

ENTRY = (
    "Sorry — my smartwatch silenced my alarm for my deep sleep, "
    "promoted itself to manager, and cost me two hours. Racing in now."
)

MAX_WORDS = 24  # brief: every message stays under 25 words


def validate(text):
    words = text.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"entry must be 1-{MAX_WORDS} words, got {len(words)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
