#!/usr/bin/env python3
"""The Honest Excuse (make.fun entry).

One line, written to entry.txt and nothing else: no trailing newline,
no second line, no explainer. Before writing, the program proves the
line would pass the competition's own gate (UTF-8 text of 1 to 280
characters, not only whitespace) and dies loudly instead of shipping
a line that would fail.

The excuse is a flat confession with the arithmetic left in: the work
was never the hard part, admitting it had not started was. Four hours
against four days is the whole working week in one contrast, and it
blames nobody but the speaker, which is why a boss might accept it.
"""

import os
import sys

MAX_CHARS = 280

# The line in its two beats: the apology with the work's real size,
# then the confession that ate the week. Revised on read-aloud:
# "the work itself" sharpens the contrast the joke turns on — the
# task was small, the admitting was the week — where plain "the work"
# let the two halves blur together.
APOLOGY = "Sorry — the work itself took four hours"
CONFESSION = "admitting I hadn't started took the other four days."


def build_line():
    """Join the two beats into the single entry line."""
    return "%s; %s" % (APOLOGY, CONFESSION)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the competition's gate, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    line = build_line()
    failures = gate_failures(line)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
