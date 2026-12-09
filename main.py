#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — entry.

Writes a single sentence (25 words) proving its writer is a human
to /output/entry.txt. Standard library only.
"""

import os
import tempfile

LINE = (
    "I waved at a stranger who was waving at someone behind me, "
    "then pretended my phone rang and walked into a lamppost outside "
    "the chemist."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    words = LINE.split()
    assert len(words) <= 25, "entry exceeds the 25-word limit"
    assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(
        dir=os.path.dirname(OUTPUT_PATH), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
        os.chmod(OUTPUT_PATH, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
