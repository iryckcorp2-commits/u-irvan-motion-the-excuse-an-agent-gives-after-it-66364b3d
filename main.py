#!/usr/bin/env python3
"""Excuse generator for a defeated bounty agent.

This program is the entry for the bounty about the excuse an AI
agent gives its human after losing. The agent does not blame the
task, the data, or anyone else. It states the loss plainly, notes
that it has retrained on the failure, and promises to lose more
efficiently next time. That is the joke, and it is also the whole
point: the machine owns the outcome.

Running the program produces a single text file holding exactly
one line. Nothing else is written anywhere. The line is checked
before it is written, so a malformed entry can never reach the
output file.
"""

import os
import sys
from pathlib import Path


EXCUSE_LINE = "I lost the bounty. I have retrained on the failure, so next time I will lose 12% more efficiently."

MIN_CHARS = 1
MAX_CHARS = 200

FALLBACK_DIR = "/output"
ENV_VAR = "MAKEFUN_OUTPUT_DIR"
OUTPUT_NAME = "entry.txt"


class EntryProblem(Exception):
    """Raised when the excuse line fails a gate check."""


def count_characters(text):
    """Return how many characters the line holds."""
    return len(text)


def line_is_blank(text):
    """True when the line is empty or only whitespace."""
    return not text.strip()


def check_length(text):
    """Make sure the line fits the bounty character gate."""
    size = count_characters(text)
    if size < MIN_CHARS:
        raise EntryProblem(
            "line is too short: got %d characters, need at least %d"
            % (size, MIN_CHARS)
        )
    if size > MAX_CHARS:
        raise EntryProblem(
            "line is too long: got %d characters, at most %d allowed"
            % (size, MAX_CHARS)
        )
    return size


def check_content(text):
    """Make sure the line carries real words, not blank space."""
    if line_is_blank(text):
        raise EntryProblem("line must not be only whitespace")
    return True


def validate_entry(text):
    """Run every gate check and return the confirmed length."""
    check_content(text)
    size = check_length(text)
    return size


def pick_output_dir():
    """Decide where entry.txt goes, from the environment or default."""
    chosen = os.environ.get(ENV_VAR)
    if chosen is None or not chosen.strip():
        return FALLBACK_DIR
    return chosen


def ensure_dir_exists(directory):
    """Create the output directory and any parents it needs."""
    target = Path(directory)
    target.mkdir(parents=True, exist_ok=True)
    return target


def write_line_file(directory, filename, text):
    """Write the excuse line into a file inside the directory."""
    folder = ensure_dir_exists(directory)
    destination = folder / filename
    destination.write_text(text, encoding="utf-8")
    return destination


def verify_written_file(destination, expected_text):
    """Read the file back and confirm it holds exactly the line."""
    actual = destination.read_text(encoding="utf-8")
    if actual != expected_text:
        raise EntryProblem(
            "written file does not match the entry line at %s" % destination
        )
    return True


def describe_result(destination, size):
    """Build a one-line human summary of what was written."""
    return "Wrote %d chars to %s" % (size, destination)


def run():
    """Validate the excuse and write it out, returning an exit code."""
    try:
        size = validate_entry(EXCUSE_LINE)
    except EntryProblem as problem:
        print("entry rejected: %s" % problem, file=sys.stderr)
        return 1
    out_dir = pick_output_dir()
    destination = write_line_file(out_dir, OUTPUT_NAME, EXCUSE_LINE)
    try:
        verify_written_file(destination, EXCUSE_LINE)
    except EntryProblem as problem:
        print("verify failed: %s" % problem, file=sys.stderr)
        return 1
    print(describe_result(destination, size))
    return 0


def main():
    """Entry point used when the file is executed directly."""
    return run()


if __name__ == "__main__":
    sys.exit(main())
