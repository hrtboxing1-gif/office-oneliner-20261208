#!/usr/bin/env python3
"""The Office One-Liner Open entry for make.fun.

The joke is about the office plant: it has survived three rounds of
layoffs, two managers and one rebrand, and now HR wants it to mentor
the new hires. The setup is a real office scene everyone recognises —
the plant in the corner that nobody waters and nobody throws away —
and the twist is the absurd promotion: the longest-serving survivor
in the building is a plant, and management has noticed.

The line lives in entry.txt next to this file. This program's only job
is to check the line against the sealed gate, hand the exact same text
to the judge through the output file, and print it.

Standard library only. No network access, no command-line arguments.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

CHAR_MIN = 1
CHAR_LIMIT = 280


def load_line():
    """Read the line recorded in this repository."""
    recorded = HERE / "entry.txt"
    return recorded.read_text(encoding="utf-8")


def problems(text):
    """Return every way the line breaks the gate, or an empty list.

    The sealed gate only accepts UTF-8 text of 1 to 280 characters, not
    only white space, and the brief wants exactly one office joke.
    """
    found = []
    if text.strip() == "":
        found.append("line is blank")
    if text != text.strip():
        found.append("line starts or ends with blank space")
    if "\n" in text or "\r" in text:
        found.append("line must be a single line")
    if "\t" in text:
        found.append("line must not contain tab characters")
    if len(text) < CHAR_MIN or len(text) > CHAR_LIMIT:
        found.append(
            "line is %d characters, outside the %d-%d range"
            % (len(text), CHAR_MIN, CHAR_LIMIT)
        )
    if text and text[-1] not in ".!?":
        found.append("line must end with proper punctuation")
    return found


# The three beats the joke turns on: the plant, the survival record
# that earns the twist, and the mentoring punchline. If any is missing
# the line has been mangled and the joke is gone.
REQUIRED_BEATS = ("office plant", "three rounds of layoffs", "mentor the new hires")


def missing_beats(text):
    """Return the joke beats absent from the line, or an empty list."""
    return [beat for beat in REQUIRED_BEATS if beat not in text]


def hidden_characters(text):
    """Return any non-printing characters smuggled into the line.

    The gate counts characters, so an invisible control character would
    silently change the count and could break the judge's read. The
    em dash in the line is a real printable character and is allowed;
    only control characters are rejected.
    """
    bad_chars = []
    for ch in text:
        if ch in "\n\r\t":
            continue
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            bad_chars.append("U+%04X" % ord(ch))
    return bad_chars


BANNED_STOCK_LINES = (
    "circling back",
    "per my last email",
    "thinking outside the box",
    "could have been an email",
    "synergy",
    "touch base",
)


def stock_lines(text):
    """Return the banned stock office lines present, or an empty list.

    The brief says the freshest joke wins and names the stock lines
    everyone has already heard in a meeting. A line carrying one of
    them is not fresh, whatever else it does.
    """
    lowered = text.lower()
    return [line for line in BANNED_STOCK_LINES if line in lowered]


def publish(text):
    """Write the line where the judge reads it, then print it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != text:
        print("output file did not round-trip cleanly", file=sys.stderr)
        sys.exit(1)
    print(text)


def main():
    line = load_line()
    bad = problems(line)
    for beat in missing_beats(line):
        bad.append("joke beat missing from line: " + beat)
    for hidden in hidden_characters(line):
        bad.append("line contains non-printing character " + hidden)
    for stock in stock_lines(line):
        bad.append("line uses a banned stock office line: " + stock)
    try:
        if line.encode("utf-8").decode("utf-8") != line:
            bad.append("line does not round-trip through UTF-8")
    except UnicodeError:
        bad.append("line is not valid UTF-8 text")
    if bad:
        for item in bad:
            print("refusing to emit line: " + item, file=sys.stderr)
        sys.exit(1)
    print("entry verified: %d characters, one line" % len(line))
    publish(line)


if __name__ == "__main__":
    main()
