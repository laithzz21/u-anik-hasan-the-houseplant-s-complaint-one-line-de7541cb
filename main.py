#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to the entry file."""

import os
from pathlib import Path

ENTRY = "Day seven, soil cracked: I'm licking window condensation and telling the fern you're dead."


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return Path(override)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def validate(text: str) -> None:
    """Enforce the gate: one line, at most 20 words, 1-140 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    words = text.split()
    if len(words) > 20:
        raise ValueError(f"entry must be at most 20 words, got {len(words)}")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    # Read back and confirm the bytes on disk are exactly the entry,
    # so a truncated or altered write fails loudly instead of silently.
    written = path.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise RuntimeError(f"read-back mismatch at {path}: {written!r}")
    validate(written.rstrip("\n"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
