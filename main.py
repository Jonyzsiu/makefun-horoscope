#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes one funny one-line horoscope for a programmer to /output/entry.txt.

The line (142 chars, inside the 1-159 gate):
    Mercury enters your deploy pipeline: a stranger's two-line review
    undoes your Friday, and the stars advise approving it before
    you read it.

Why this line: it reads like a real horoscope until the last few words —
a planet, a forecast, second person, days ahead — then turns on
developer life (deploy pipeline, code review, Friday) with a sting
every developer recognises. It stays clear of the stock material
(works on my machine, 404, coffee, turn it off and on again).

Deterministic: no randomness, no clock, no network, no environment input.
The same bytes come out on every run.
"""

import os
import sys

LINE = (
    "Mercury enters your deploy pipeline: a stranger's two-line review "
    "undoes your Friday, and the stars advise approving it before "
    "you read it."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")

MAX_LEN = 159


def validate_line(text):
    """Check the line against the competition gate and the brief.

    Gate: UTF-8 text, 1 to 159 characters, not only white space, one line.
    Brief: a one-line horoscope for a programmer — star-sign/forecast
    framing, coding work at its centre, second person, no stock jokes.
    Returns a list of problems (empty means valid).
    """
    problems = []
    if not text.strip():
        problems.append("line is empty or only white space")
    if not 1 <= len(text) <= MAX_LEN:
        problems.append(
            "line is %d characters, outside the 1-%d gate" % (len(text), MAX_LEN)
        )
    if "\n" in text.strip():
        problems.append("line spans more than one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("line is not valid UTF-8 text: %s" % exc)
    if "Mercury" not in text and "stars" not in text:
        problems.append("line has no horoscope framing (no sign or stars)")
    if "deploy" not in text and "review" not in text:
        problems.append("line has no coding work at its centre")
    if "you" not in text.lower():
        problems.append("line is not in the horoscope's second person")
    for stock in ("works on my machine", "404", "coffee", "turn it off"):
        if stock in text.lower():
            problems.append("line uses stock programmer material: %s" % stock)
    return problems


def main():
    problems = validate_line(LINE)
    if problems:
        for problem in problems:
            print("error: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.path.dirname(OUTPUT_PATH) or "."
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(LINE.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
