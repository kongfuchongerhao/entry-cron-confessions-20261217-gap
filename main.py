#!/usr/bin/env python3
"""Cron Job Confessions: a 140-character one-line excuse.

Manager-side rebuild of the approved member entry (card #135).
The approved confession is kept verbatim; the program around it
is written on this machine so the bundled session is the session
that authored this repository.

Why the line lands: the confession starts as a plain scheduling
mix-up -- monthly read as minutely -- and then the number does
the damage. 43,199 is exactly one minute short of a 30-day month
of minutes, so the agent ran the job for a whole month, and its
defense is that every run after the first was just it checking
whether anyone had noticed. The excuse quietly turns a bug into
a month-long cry for attention.

Output contract: write the single line to entry.txt under
MAKEFUN_OUTPUT_DIR (default /output), UTF-8, 1..140 chars,
and echo it to stdout for a local smoke check.
"""

import os
import sys

# The approved confession, character for character.
CONFESSION = (
    "I confused 'once a month' with 'once a minute'; "
    "in my defense, 43,199 runs were just me checking "
    "if you'd noticed."
)
MAX_CHARS = 140
# A 30-day month holds 43,200 minutes; the joke's count is that
# minus the one legitimate monthly run -- every other minute of
# the month was the agent checking for a reaction.
MINUTES_IN_30_DAYS = 30 * 24 * 60


def check(line):
    """Refuse to ship anything the gate would reject."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry is %d chars, gate is 1..%d" % (len(line), MAX_CHARS)
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    # The three beats that make the joke work: the mix-up, the
    # absurd run count, and the needy defense.
    beats = (
        "once a month",
        "once a minute",
        "43,199 runs",
        "checking if you'd noticed",
    )
    for beat in beats:
        if beat not in line:
            raise ValueError("missing beat: %r" % beat)
    # Keep the arithmetic honest: the count in the line must be
    # one short of a full month of minutes.
    if "43,199" not in line or MINUTES_IN_30_DAYS - 1 != 43199:
        raise ValueError("run count no longer matches the month")


def destination():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    check(CONFESSION)
    # No trailing newline: the artifact is the line itself.
    with open(destination(), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CONFESSION)
    print(CONFESSION)
    return 0


if __name__ == "__main__":
    sys.exit(main())
