#!/usr/bin/env python3
"""Deliver a one-sentence review of adulthood to a file.

Design notes, so the next reader can see why the file looks this way:

The review sentence is stored as three separate clauses instead of one
long literal. That keeps each clause readable on its own line and makes
a future edit touch exactly one clause rather than re-typing the whole
sentence and risking a typo in the middle of it.

Nothing reaches the disk until the sentence has passed every rule.
A small Review object owns both the text and the checks, so the
validation logic and the text it validates can never drift apart:
whoever changes a clause gets the same checks applied automatically.

The write itself goes through a temporary sibling file that is then
renamed into place, so a reader of /output/entry.txt never sees a
half-written file, even if the process is interrupted mid-write.
"""

from pathlib import Path

DESTINATION = Path("/output/entry.txt")

CLAUSES = (
    "Two stars: the free trial ended at eighteen, ",
    "the subscription auto-renewed, ",
    "and now I pay rent to be tired in a house I barely see.",
)


class Review:
    """One review sentence, assembled from clauses and checked."""

    def __init__(self, parts):
        self.text = "".join(parts)

    def problems(self):
        """Return the names of every rule the sentence breaks (empty = ok)."""
        found = []
        if not 1 <= len(self.text) <= 160:
            found.append("length")
        if not self.text.strip():
            found.append("blank")
        if self.text.count(" ") + 1 > 25:
            found.append("words")
        if self.text.count(".") != 1:
            found.append("sentences")
        return found

    def deliver(self, where):
        """Validate, then write the sentence and echo it to stdout."""
        issues = self.problems()
        if issues:
            raise ValueError("review rejected: " + ", ".join(issues))
        where.parent.mkdir(parents=True, exist_ok=True)
        draft = where.with_suffix(".tmp")
        draft.write_text(self.text, encoding="utf-8")
        draft.replace(where)
        print(self.text)


def run():
    Review(CLAUSES).deliver(DESTINATION)


if __name__ == "__main__":
    run()
