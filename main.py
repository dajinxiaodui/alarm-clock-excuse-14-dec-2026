#!/usr/bin/env python3
"""Write one funny line: the alarm clock's excuse for not waking you."""

import os
from pathlib import Path

LINE = (
    "I did ring at seven\u2014from under the dresser, where you threw me "
    "on Tuesday; alarms learn to whisper after their first workplace injury."
)

MAX_CHARS = 200  # sealed gate: /output/entry.txt must be 1-200 characters


def main() -> None:
    char_count = len(LINE)
    assert 1 <= char_count <= MAX_CHARS, (
        f"char count {char_count} outside 1-{MAX_CHARS}"
    )
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

    print(LINE)
    print(f"characters: {char_count}/{MAX_CHARS}")


if __name__ == "__main__":
    main()
