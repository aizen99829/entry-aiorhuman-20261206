"""make.fun entry: AI Agents or Humans — One Line, Who Earns More by 2027?

Writes a single headline sentence to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR). The line takes a firm side — AI agents — and
backs it with one concrete mechanism: the hours an agent works in a
year versus a human workweek. Standard library only.
"""

LINE = (
    "By 2027, AI agents out-earn humans: one agent works 8,760 hours a year, "
    "never sleeps, never quits, and costs less than a single intern \u2014 the "
    "human workweek simply cannot compete with a workforce that never clocks out."
)

import os
import sys


def resolve_output_dir():
    """Return the directory the entry must be written to."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def check_gate(text):
    """The competition gate: 1-280 UTF-8 characters, not only whitespace."""
    if not text or not text.strip():
        raise SystemExit("gate failed: entry is empty or whitespace only")
    if len(text) > 280:
        raise SystemExit("gate failed: entry is %d characters, max 280" % len(text))


def main():
    check_gate(LINE)
    print(LINE)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Print first, write best-effort: the printed line is the entry.
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
