#!/usr/bin/env python3
"""Write the bounty entry line to /output/entry.txt.

Set OUTPUT_PATH to override the destination for local testing;
the default grader path is /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "BUG: Baby app says my newborn weighs 82 kilos since I weighed "
    "us together and forgot to subtract me"
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-200 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    override = os.environ.get("OUTPUT_PATH")
    if override:
        destination = Path(override)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY + "\n", encoding="utf-8")
        return

    try:
        destination = Path("/output/entry.txt")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        # Local fallback when /output is not writable.
        destination = Path("output/entry.txt")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
