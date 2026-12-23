#!/usr/bin/env python3
"""One word for your Wi-Fi speed right now, plus a punchy note.

Deterministic, standard library only. Validates the brief limits:
total entry 1 to 180 characters, note at most eight words and
at most 100 characters.
"""

from pathlib import Path

WORD = "Archaeological"
NOTE = "downloads come with carbon dating included."
ENTRY = f"{WORD}: {NOTE}"


def validate(entry: str, note: str) -> None:
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry length {len(entry)} outside 1..180")
    if len(note) > 100:
        raise ValueError(f"note length {len(note)} exceeds 100")
    if len(note.split()) > 8:
        raise ValueError(f"note has {len(note.split())} words, max 8")
    if len(WORD.split()) != 1:
        raise ValueError("lead must be exactly one word")


def main() -> None:
    validate(ENTRY, NOTE)
    targets = [Path("output/entry.txt"), Path("/output/entry.txt")]
    written = []
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY, encoding="utf-8")
            written.append(str(target))
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt anywhere")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"note words: {len(NOTE.split())}")
    print(f"written: {', '.join(written)}")


if __name__ == "__main__":
    main()
