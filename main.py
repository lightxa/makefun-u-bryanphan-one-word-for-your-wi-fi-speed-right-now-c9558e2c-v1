#!/usr/bin/env python3
"""Deterministic one-word Wi-Fi speed entry writer."""

from pathlib import Path

ENTRY = "Archaeological: downloads come with carbon dating included."
MAX_TOTAL_CHARS = 180
MAX_NOTE_WORDS = 8
MAX_NOTE_CHARS = 100


def validate(entry: str) -> tuple[str, str]:
    if len(entry) > MAX_TOTAL_CHARS:
        raise ValueError(f"entry too long: {len(entry)} > {MAX_TOTAL_CHARS}")
    if ":" not in entry:
        raise ValueError("entry must contain ':' separating word and note")
    word, note = entry.split(":", 1)
    word = word.strip()
    note = note.strip()
    if not word or len(word.split()) != 1:
        raise ValueError("word part must be exactly one word")
    if not word.isalpha():
        raise ValueError("word part must contain letters only")
    if not note:
        raise ValueError("note part must not be empty")
    if len(note.split()) > MAX_NOTE_WORDS:
        raise ValueError(f"note has too many words: {len(note.split())} > {MAX_NOTE_WORDS}")
    if len(note) > MAX_NOTE_CHARS:
        raise ValueError(f"note too long: {len(note)} > {MAX_NOTE_CHARS}")
    return word, note


def write_outputs(entry: str) -> list[Path]:
    written: list[Path] = []
    local = Path("output/entry.txt")
    local.parent.mkdir(parents=True, exist_ok=True)
    local.write_text(entry + "\n", encoding="utf-8")
    written.append(local)
    absolute = Path("/output/entry.txt")
    try:
        absolute.parent.mkdir(parents=True, exist_ok=True)
        absolute.write_text(entry + "\n", encoding="utf-8")
        written.append(absolute)
    except OSError:
        pass
    return written


def main() -> None:
    word, note = validate(ENTRY)
    written = write_outputs(ENTRY)
    print(ENTRY)
    print(
        f"word={word} note_words={len(note.split())} "
        f"note_chars={len(note)} total_chars={len(ENTRY)}"
    )
    for path in written:
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
