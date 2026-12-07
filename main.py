#!/usr/bin/env python3
"""Write a one-line cat name story for make.fun."""
import os
from pathlib import Path

LINE = (
    "His name is Invoice because he showed up uninvited, returns every month, "
    "and somehow costs more the longer we pretend he isn't ours."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
