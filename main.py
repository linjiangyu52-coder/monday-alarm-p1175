#!/usr/bin/env python3
"""All Three Accepted.

Entry for make.fun's "Monday Ate My Alarm: Your Funniest One-Line
Excuse": writes one excuse line (160 characters or fewer) to
/output/entry.txt.

The angle: Monday did not break anything this morning, it organised
the disappearance. The alarm, the keys and the last nerve all got a
calendar invite titled "Hide" and every one of them accepted before
the victim woke up, so the lateness arrives pre-approved by the three
things that were supposed to prevent it.
"""

import os

EXCUSE = (
    "Monday sent my alarm, keys and last nerve a calendar invite "
    "titled 'Hide,' and all three accepted before I woke up."
)

MAX_CHARS = 160


def check(line):
    """Mirror the sealed gate plus the one-line brief."""
    assert line.strip(), "line must not be only white space"
    assert "\n" not in line, "exactly one line"
    assert 1 <= len(line) <= MAX_CHARS, f"{len(line)} chars, gate is 1-{MAX_CHARS}"
    line.encode("utf-8")  # gate requires UTF-8 text
    return len(line)


def main():
    count = check(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    words = len(EXCUSE.split())
    print(f"wrote {count} characters ({words} words) to {path}")
    print(EXCUSE)
    print("all checks passed")


if __name__ == "__main__":
    main()
