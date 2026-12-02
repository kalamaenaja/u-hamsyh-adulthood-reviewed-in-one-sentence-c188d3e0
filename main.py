#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Entry for the make.fun bounty
"Adulthood, Reviewed in One Sentence"
(u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0).

Writes a single original funny line — a one-sentence product review
of being an adult — to /output/entry.txt (1-160 characters, UTF-8),
and prints it to stdout as well.

How the joke is built: it stays in the voice of an online store
review the whole way through. Adulthood is framed as a product with
a free trial (childhood, ending at eighteen) and a subscription
nobody remembers signing up for — then the punchline lands on the
most concrete adult bill there is, rent, paid for a house the buyer
is too tired and too busy to actually live in. The sting is that
the reviewer keeps paying anyway, because there is no cancel button.
"""

import os

LINE = (
    "Two stars: the free trial ended at eighteen, the subscription "
    "auto-renewed, and now I pay rent to be tired in a house I barely see."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip(), "line must not be only whitespace"
    assert len(LINE.split()) <= 25, f"line is {len(LINE.split())} words, max 25"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
