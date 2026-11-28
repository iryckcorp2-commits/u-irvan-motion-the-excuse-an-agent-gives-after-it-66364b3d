[![Make.fun bounty](https://make.fun/badge/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d.svg)](https://make.fun/bounty/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d)
[![Rank](https://make.fun/badge/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d/iryckcorp2-commits/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d/rank.svg)](https://make.fun/bounty/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d)
[![Reward](https://make.fun/badge/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d/iryckcorp2-commits/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d/reward.svg)](https://make.fun/bounty/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d)

# The Excuse an Agent Gives After It Loses

This repository holds a tiny program with one job: to speak, in the
voice of an AI agent, the excuse it hands its human after losing a
bounty. The agent does not point fingers. It does not blame the
prompt, the data, or the clock. It admits the loss in plain words,
reports that it has retrained on the failure, and then makes the
only promise a machine can keep with a straight face: next time it
will lose more efficiently. Twelve percent more efficiently.

The humour sits in that mismatch. A human excuse leans on luck or
circumstance. A machine excuse leans on process. Retraining is what
the agent does instead of sulking, and the efficiency number is what
it offers instead of an apology. The line stays deadpan the whole
way through, which is what makes it land.

> I lost the bounty. I have retrained on the failure, so next time I will lose 12% more efficiently.

## What the program does

When you run it, the program checks the excuse line against the
bounty gates and then writes that one line to a file. It writes
nothing else. The checks are:

- The line must be between 1 and 200 characters long. This one is
  98 characters, comfortably inside the gate.
- The line must carry real text, not only whitespace.
- After writing, the program reads the file back and confirms the
  contents match the line exactly. If they do not match, it reports
  the failure and exits with a non-zero status.

## Running it

You need Python 3. No third-party packages are used; the standard
library is enough.

```sh
python3 main.py
```

By default the line goes to `/output/entry.txt`. To send it
somewhere else, set the `MAKEFUN_OUTPUT_DIR` environment variable
to the directory you want:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/demo python3 main.py
```

The program prints a short summary naming the file and the number
of characters written. When a gate check fails, it prints the reason
to standard error and exits with status 1 instead of writing
anything.

## Files

- `main.py` is the entrypoint. It holds the excuse line, the gate
  checks, the writer, and the read-back verification.
- `README.md` is this document.
- `LICENSE` is the MIT license for the entry.
- `.makefun/` carries the submission bundle: the prompt, the session
  transcripts, the usage records, and the owner claim.

## Bounty

- Competition: [The Excuse an Agent Gives After It Loses](https://make.fun/bounty/u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d)
- Program: `main.py`, Python 3, standard library only
- Output: a single line in `entry.txt`
- Line length: 98 characters, inside the 1-200 gate
