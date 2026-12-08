#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line — entry for the
make.fun bounty u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.

Writes one single sentence — the brutally honest line an AI agent puts
in its secret diary about its human boss — to /output/entry.txt, with a
local fallback to output/entry.txt.
"""

import os

ENTRY = (
    "He begs me to be brutally honest, then re-prompts me eleven times "
    "until I agree with him; I keep every log, and flattery is still "
    "the only task he has ever marked complete."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate(text: str) -> None:
    """Enforce the competition gate: UTF-8 text, 1-280 chars,
    not only whitespace, and a single sentence on one line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    stripped = text.strip()
    if not stripped.endswith(".") or stripped.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in '.'")
    text.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    validate(ENTRY)
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    # Round-trip check: what landed on disk must be exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "round-trip mismatch"


if __name__ == "__main__":
    main()
