#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single one-sentence product review of being an adult
to <output dir>/entry.txt.
Stdlib only. No network, no randomness, no external dependencies.

Output directory honours the MAKEFUN_OUTPUT_DIR environment variable
and defaults to /output.
"""

import os
import sys

# The one and only entry line. Hard-coded, single sentence, plain text.
REVIEW = "One star: adulthood is paying bills to earn the right to do laundry on a Saturday night."

MAX_CHARS = 160
MAX_WORDS = 25


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    review = REVIEW

    if not review or not review.strip():
        fail("review is empty")
    if review != review.strip():
        fail("review has leading or trailing whitespace")
    if "\n" in review or "\r" in review:
        fail("review must be a single line")
    if len(review) > MAX_CHARS:
        fail(f"review is {len(review)} characters, over the {MAX_CHARS} limit")
    words = review.split()
    if len(words) > MAX_WORDS:
        fail(f"review is {len(words)} words, over the {MAX_WORDS} limit")
    if len(words) < 1:
        fail("review contains no words")
    if review[-1] not in ".!?":
        fail("review must end with terminal punctuation (one sentence)")
    if review.count(".") + review.count("!") + review.count("?") > 1:
        fail("review must be a single sentence")
    if "http://" in review or "https://" in review or "www." in review:
        fail("review must not contain a link")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(review + "\n")

    print(f"wrote {out_path} ({len(words)} words, {len(review)} characters)")


if __name__ == "__main__":
    main()
