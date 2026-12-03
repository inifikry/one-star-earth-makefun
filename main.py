"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.

The review is a fixed, hand-written text: a hotel-room grievance
(the alarm clock) told deadpan, closing on a review-site verdict.
"""

import os

REVIEW = (
    "The hotel room came with a small white box that screamed at 6am "
    "and could not be reasoned with, and the locals insist this is a "
    "feature. One star; the planet has potential, but management "
    "clearly never stays here."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    text = REVIEW
    assert 1 <= len(text) <= 250, f"review is {len(text)} chars"
    assert text.strip(), "review must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
