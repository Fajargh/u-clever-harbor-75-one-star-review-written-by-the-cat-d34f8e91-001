"""One-Star Review, Written by the Cat.

A Python 3.13 program (standard library only) for make.fun's
"One-Star Review, Written by the Cat" bounty.

It writes a single one-star review, in the voice of a house cat, of its
owner's work-from-home setup to /output/entry.txt. The review is kept to
about 20 words and well inside the gate's 1-130 character limit, with a
clear feline grievance (evicted from the keyboard, blamed for dropped
calls) and a punchline that lands (the cardboard box had better Wi-Fi).
"""

import os

REVIEW = (
    "One star. Laptop on his lap, me on the keyboard, every call crashed, "
    "yet somehow I'm the problem. The box had better Wi-Fi."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the review to /output/entry.txt and print it."""
    # Gate self-check: the sealed scorer requires UTF-8 text of 1 to 130
    # characters, not only white space.
    assert 1 <= len(REVIEW) <= 130, f"review is {len(REVIEW)} chars"
    assert REVIEW.strip(), "review must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
