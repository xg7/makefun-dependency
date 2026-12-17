#!/usr/bin/env python3
"""Entry for make.fun bounty: Just One More Dependency.

Repo: xg7/makefun-dependency
One-line joke about a tiny dependency that drags in 47 friends.
"""

from pathlib import Path

ENTRY = (
    "It's just one tiny package, I promise. It only brings 47 friends, "
    "three native builds, and a README that says trust me."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
# One tiny package, 47 friends.
# Written in a fresh session for the 17 Dec 2026 round.
assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
