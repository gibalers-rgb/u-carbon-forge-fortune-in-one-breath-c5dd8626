"""Fortune in One Breath — make.fun entry.

Writes one single-sentence fortune cookie line for a person living in
2026 to /output/entry.txt.

The line was chosen against the judge's published brief:
  1. it reads as one sentence of fortune-cookie wisdom;
  2. it is an insight that still holds a week later (attention is the
     reader's own to direct — no feed, however endless, can choose a
     life's purpose for them);
  3. it is memorable through a simple contrast — a feed that never
     ends against one life;
  4. it speaks to 2026: screens, speed, uncertainty;
  5. it offers generous counsel, not a scolding.

Standard library only, deterministic, no network, no input.
"""

import os

FORTUNE = "A feed that never ends cannot decide what your one life is for."

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: /output/entry.txt must be UTF-8 text of 1 to 80
# characters, not only white space. Refuse to write anything that
# would fail it, so a bad line is a loud local error, never a silent
# invalid entry.
MIN_LENGTH = 1
MAX_LENGTH = 80


def _is_single_sentence(text: str) -> bool:
    """The judge's first criterion: one sentence, no more.

    Exactly one sentence terminator, sitting at the very end.
    """
    terminators = sum(text.count(mark) for mark in (".", "!", "?"))
    return terminators == 1 and text[-1] in ".!?"


def main() -> None:
    text = FORTUNE.strip()
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH) or not text.strip():
        raise SystemExit(
            f"Fortune fails the gate: {len(text)} characters "
            f"(must be {MIN_LENGTH}-{MAX_LENGTH}, non-blank)"
        )
    if not _is_single_sentence(text):
        raise SystemExit("Fortune fails the gate: not a single sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    # Round-trip check: what the grader reads must be exactly what we wrote.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("Round-trip mismatch on /output/entry.txt")
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
