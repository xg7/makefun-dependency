#!/usr/bin/env python3
"""Just One More Dependency — a one-line joke for make.fun.

The joke: a single tiny package that quietly drags in 47 friends,
three native builds, and a README that just says "trust me".
"""

import os

JOKE = (
    "It's just one tiny package, I promise. It only brings 47 friends, "
    "three native builds, and a README that says trust me."
)

MIN_LEN = 1
MAX_LEN = 200


def check_length(text):
    size = len(text)
    if not MIN_LEN <= size <= MAX_LEN:
        raise ValueError(
            "entry must be %d-%d characters, got %d" % (MIN_LEN, MAX_LEN, size)
        )
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    return size


def save_entry(text, target="/output/entry.txt"):
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    return target


def run():
    size = check_length(JOKE)
    saved = save_entry(JOKE)
    print("Saved %d characters to %s" % (size, saved))
    print(JOKE)


if __name__ == "__main__":
    run()
