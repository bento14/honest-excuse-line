#!/usr/bin/env python3
"""The Honest Excuse (make.fun entry, v2).

One line, written to entry.txt and nothing else: no trailing newline,
no second line, no explainer. Before writing, the program proves the
line would pass the competition's own gate (UTF-8 text of 1 to 280
characters, not only whitespace) and dies loudly instead of shipping
a line that would fail.

V2 replaces v1's procrastination arithmetic (four hours / four days),
which fell in round 2, with a different premise: a deadline quietly
renegotiated with the wrong person. The speaker asked for an
extension, granted it, and forgot the boss was a party to the deal.
Blame stays entirely on the speaker, which is why a boss might
accept it, and the twist lands in the final clause.
"""

import os
import sys

MAX_CHARS = 280

# The line in its three beats: the request, the self-grant, and the
# confession that the boss was never told. Second editing pass, after
# re-reading criterion 1 (an excuse a boss might accept): "in my head"
# became "myself" so the self-dealing is explicit and shorter, and
# "you," was added so the boss is addressed on the page, not merely
# implied by "the only other person involved".
REQUEST = "Sorry — I asked myself for an extension"
GRANT = "granted it"
CONFESSION = "and forgot to tell you, the only other person involved."


def build_line():
    """Join the three beats into the single entry line."""
    return "%s, %s, %s" % (REQUEST, GRANT, CONFESSION)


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
