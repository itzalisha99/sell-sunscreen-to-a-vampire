"""Sell Sunscreen to a Vampire — one-line pitch.

Writes the single line that sells sunscreen to a vampire to
/output/entry.txt. Gate: UTF-8 text, 1-199 characters, one line.

V1 line: the vampire's problem is not vanity, it is six centuries of
never seeing daylight. The pitch sells the one thing sunscreen buys a
vampire that nothing else can: a day. The "night shift" twist frames
eternal darkness as a job the vampire never chose, and lunch in the
sun is the concrete, ordinary daylight pleasure the bottle unlocks.

REVISION (self-judged against the judge's brief, criterion by criterion):
v1 never says the word "vampire" — criterion 1 is the FIRST decider, so a
rival line that names the vampire outright beats v1 there. And "lunch in
the sun" is a weaker twist than the sun problem allows: for a vampire the
sun means death, so the sharpest twist is not lunch, it is a TAN — the
one thing a vampire has never had in 600 years. "His first tan" is
funnier (criterion 2), fresher than lunch/brunch (criterion 4), names the
vampire (criterion 1). It is three bytes longer than v1 (88 vs 85), so
criterion 5 slightly favours v1 on size — but criteria 1, 2 and 4 outweigh
that, and the line still reads cleanly in a single breath.
Final line keeps the night-shift frame and swaps the payoff to the tan.
"""

import os

LINE = "After 600 years on the night shift, one bottle of SPF 5000 buys a vampire his first tan."


def validate(text: str) -> None:
    """Mirror the bounty gate: 1-199 chars, UTF-8, one line, not blank."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > 199:
        raise ValueError("entry must be at most 199 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
