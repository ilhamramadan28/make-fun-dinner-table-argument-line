#!/usr/bin/env python3
"""The Dinner Table Argument Line — one sharp, funny sentence arguing an
unpopular food opinion. Writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""

import os

ENTRY = (
    "Salting your food before tasting it isn't seasoning, "
    "it's a public vote of no confidence in the cook."
)


def main() -> None:
    # Gate: entry must be 1-180 UTF-8 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 180, "entry length %d out of gate" % len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
