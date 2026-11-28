#!/usr/bin/env python3
"""Bounty entry: the excuse of a losing agent.

An AI agent has lost a bounty. It must explain itself to its
human. It does not invent a scapegoat. It reports the loss, notes
the retraining it has already done on the failure, and commits to
losing with greater efficiency next time around. The number is
specific on purpose: twelve percent. A vague promise would sound
human. A measured one sounds like a machine that has already
turned the defeat into a training run.

This file is the whole entry. It validates the excuse line, writes
it to a single output file, and then reads that file back to prove
the write landed intact. It uses only the Python standard library.
"""

import os
import sys
from pathlib import Path


EXCUSE = "I lost the bounty. I have retrained on the failure, so next time I will lose 12% more efficiently."

LOWER = 1
UPPER = 200

DEFAULT_OUT = "/output"
OUT_ENV = "MAKEFUN_OUTPUT_DIR"
OUT_FILE = "entry.txt"


class BadEntry(Exception):
    """The excuse line failed one of the bounty gates."""


def measure(text):
    """How long the excuse line is, in characters."""
    return len(text)


def has_words(text):
    """Whether the line holds anything beyond blank space."""
    return bool(text.strip())


def enforce_bounds(text):
    """Reject a line that falls outside the character gate."""
    size = measure(text)
    if size < LOWER:
        raise BadEntry("line too short: %d chars, minimum is %d" % (size, LOWER))
    if size > UPPER:
        raise BadEntry("line too long: %d chars, maximum is %d" % (size, UPPER))
    return size


def enforce_words(text):
    """Reject a line that is blank or only whitespace."""
    if not has_words(text):
        raise BadEntry("line must contain words, not only whitespace")
    return True


def confirm_line(text):
    """Apply every gate and hand back the confirmed size."""
    enforce_words(text)
    return enforce_bounds(text)


def choose_folder():
    """Pick the output folder from the environment or the default."""
    value = os.environ.get(OUT_ENV)
    if value and value.strip():
        return value
    return DEFAULT_OUT


def make_folder(path):
    """Ensure the output folder exists, creating parents as needed."""
    folder = Path(path)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def save_line(folder, name, text):
    """Store the excuse line as a file inside the folder."""
    place = make_folder(folder) / name
    place.write_text(text, encoding="utf-8")
    return place


def confirm_saved(place, text):
    """Read the file back and demand it match the excuse line."""
    found = place.read_text(encoding="utf-8")
    if found != text:
        raise BadEntry("file at %s does not match the excuse line" % place)
    return True


def gate_text():
    """Human-readable form of the character gate, for messages."""
    return "%d-%d characters" % (LOWER, UPPER)


def summarise(place, size):
    """One short line describing the finished write."""
    return "Wrote %d chars to %s" % (size, place)


def note_gate():
    """Mention the gate on standard error when asked for verbosity."""
    if os.environ.get("MAKEFUN_VERBOSE"):
        print("gate: %s" % gate_text(), file=sys.stderr)


def execute():
    """Run the checks, write the file, verify it, report, exit code."""
    note_gate()
    try:
        size = confirm_line(EXCUSE)
    except BadEntry as err:
        print("entry rejected: %s" % err, file=sys.stderr)
        return 1
    folder = choose_folder()
    place = save_line(folder, OUT_FILE, EXCUSE)
    try:
        confirm_saved(place, EXCUSE)
    except BadEntry as err:
        print("verify failed: %s" % err, file=sys.stderr)
        return 1
    print(summarise(place, size))
    return 0


def main():
    """Standard entry point for direct execution."""
    return execute()


if __name__ == "__main__":
    sys.exit(main())
