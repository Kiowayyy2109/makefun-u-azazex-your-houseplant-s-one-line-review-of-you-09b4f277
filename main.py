#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You -- a make.fun entry.

A program (this file) writes one line of text to /output/entry.txt:
the review a houseplant would give its owner as a caretaker, in the
plant's own dry, long-suffering voice. Pure standard library,
deterministic, no network.
"""

import os

# Candidates drafted against the judge's brief, in its stated order:
# plant voice first, then comic timing, originality, and economy.
CANDIDATES = [
    (
        "Watered twice in six months: once at the shop, and once when his "
        "date was coming over and he needed me to look alive. The sunny "
        "spot he promised in March is still behind the router."
    ),
    (
        "He talks to me every morning, which is sweet, but I would trade "
        "every pep talk for one glass of water that arrives before my "
        "leaves start writing their own reviews."
    ),
    (
        "Drowned in April, forgotten in May, rescued in June with a mister "
        "and a photoshoot. I am not thriving; I am surviving out of spite, "
        "and the new leaf is a cry for help."
    ),
    (
        "Five stars for the window he promised, one star for the water I "
        "got. He keeps telling people I'm basically a cactus now. Reader, "
        "I am a fern."
    ),
    (
        "My care label said bright indirect light and water weekly. He "
        "read it once, nodded like a man signing a treaty, and has "
        "freestyled ever since. I photosynthesize out of habit, not hope."
    ),
]

# The plant picked the first: two concrete scenes, the driest voice,
# and a punchline that lands on the last word.
REVIEW = CANDIDATES[0]

MAX_CHARS = 199


def validate(text: str) -> str:
    """Enforce the entry gate: one line, 1..199 chars, not only blanks."""
    if text != text.strip():
        raise ValueError("review must not carry leading/trailing blanks")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"review must be 1..{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("review must not be only white space")
    return text


def main() -> None:
    review = validate(REVIEW)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(review)
    print(f"wrote {len(review)} chars to {path}")


if __name__ == "__main__":
    main()
