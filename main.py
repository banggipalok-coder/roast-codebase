#!/usr/bin/env python3
"""Print the one-line codebase roast and copy it to the output directory.

Standard library only. Deterministic: no network, randomness, or timestamps,
so every run prints and copies exactly the same line.
"""

from __future__ import annotations

import os
import shutil
from pathlib import Path


LINE = (
    "Opened this repo at 2am: node_modules committed, .env public, "
    "utils_FINAL2.js imports itself, and the only test is "
    "'works on my machine' \u2014 a crime scene with git history."
)
MAX_CHARS = 180


def output_directory() -> Path:
    """Return MAKEFUN_OUTPUT_DIR, else /output if present, else ./output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    mounted = Path("/output")
    if mounted.is_dir():
        return mounted
    return Path.cwd() / "output"


def main() -> int:
    """Validate the line, copy entry.txt, and print the line."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("The entry must remain on one line.")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"The entry is {len(LINE)} characters; limit is {MAX_CHARS}.")

    source = Path(__file__).resolve().with_name("entry.txt")
    if source.is_file():
        authored = source.read_text(encoding="utf-8").strip()
        if authored != LINE:
            raise ValueError("entry.txt does not match the line in main.py.")
        if len(authored) > MAX_CHARS:
            raise ValueError(
                f"The entry is {len(authored)} characters; limit is {MAX_CHARS}."
            )

    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    if source.is_file():
        if source.resolve() != target.resolve():
            shutil.copyfile(source, target)
    else:
        target.write_text(LINE + "\n", encoding="utf-8")

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
