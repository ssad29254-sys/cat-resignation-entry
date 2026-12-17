#!/usr/bin/env python3
"""Cat resignation entry, rebuilt during the open window.

A formal memo voice collides with vacuum fear, closed doors, and
the insult of being summoned with a noise instead of a name.
Revised in the competition window.
"""
import os

ENTRY_TEXT = (
    "Dear Management, I resign over the vacuum, closed doors, and being "
    "summoned as 'pspsps'; I shall remain rent-free and expect dinner at six."
)
OUTPUT_PATH = "/output/entry.txt"
WORD_LIMIT = 25


def check_words(text):
    words = text.split()
    if len(words) > WORD_LIMIT:
        raise ValueError(len(words))
    return text


def save_entry(text):
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def run():
    # The cat quits the job, never the house or the dinner schedule.
    checked = check_words(ENTRY_TEXT)
    print(checked)
    save_entry(checked)


if __name__ == "__main__":
    run()
