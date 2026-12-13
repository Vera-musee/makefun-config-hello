#!/usr/bin/env python3
"""Write the one-line excuse for the 400-line config file."""
import os
from pathlib import Path

LINE = "It wasn't a config file, it was a 400-line insurance policy against the intern who once deleted production on a Friday."
MAX_CHARS = 140


def main() -> None:
    if not LINE.strip():
        raise ValueError("entry line is empty")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} chars, limit is {MAX_CHARS}")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    if LINE != LINE.strip() or LINE[-1] not in ".!?":
        raise ValueError("entry must be trimmed and end with punctuation")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
