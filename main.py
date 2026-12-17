"""Entry for the make.fun bounty: Grandma's Funniest One-Liner.

Writes the entry text to /output/entry.txt (or a path given as argv[1]).
"""
# Grandma's casserole diplomacy, in one line. Revised for punch.
# (Entry text itself is unchanged and within the limit.)
import os
import sys

ENTRY = "Dear, I told the church ladies you're single, so three casseroles arrive Saturday. You're welcome. Love, Grandma"


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
