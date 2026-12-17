"""Explain a modern job to Grandma in exactly one sentence.

Chosen job: baby sleep coach. The comedy is the contrast between
today's exhausted parents, who pay a stranger for help settling their
baby, and Grandma herself, who did the same work six times over and
never charged anyone a penny. The job title lands at the very end,
after the joke, so the work is recognisable once the laugh arrives.

The program writes the single line to the path in the ENTRY_OUTPUT
environment variable when set, and to /output/entry.txt otherwise.
Before writing, it checks the line still honours the bounty limits:
one sentence, at most 25 words, at most 200 characters.
"""

import os

LINE = (
    "Parents pay me to teach babies to sleep, which you did six times "
    "without charging a penny: I'm a baby sleep coach."
)

MAX_WORDS = 25
MAX_CHARS = 200


def check(line: str) -> None:
    """Raise ValueError if the line breaks the one-sentence limits."""
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"line has more than {MAX_WORDS} words")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line has more than {MAX_CHARS} characters")
    if sum(line.count(mark) for mark in ".!?") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")


def main() -> None:
    """Validate the line, then write it to the entry output path."""
    check(LINE)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
