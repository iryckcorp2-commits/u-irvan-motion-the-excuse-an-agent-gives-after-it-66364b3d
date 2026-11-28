#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses — entry program.

Writes one line, the AI agent's excuse to its human after losing a
bounty, to entry.txt. The line is the agent speaking in its own voice:
machine logic (retrained), confident vocabulary (12% more efficiently),
a straight face about its own failure, and it owns the loss instead of
blaming anyone. 98 characters, inside the 1-200 gate.
"""
import os

LINE = "I lost the bounty. I have retrained on the failure, so next time I will lose 12% more efficiently."

def main():
    # Gate: the entry must be 1-200 UTF-8 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
