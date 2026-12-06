#!/usr/bin/env python3
"""AI Agents or Humans: One Line -- Who Earns More by 2027?

Writes exactly one line (at most 280 characters) picking a side and
giving its sharpest reason, to entry.txt in the output directory.

Output directory resolution, in order:
  1. $MAKEFUN_OUTPUT_DIR, when set
  2. /output, when it exists
  3. ./output

Python 3.13, standard library only, fully deterministic.
"""

import os
from pathlib import Path

LINE = (
    "AI agents earn more by 2027: one agent-hour sells a thousand "
    "times for the cost of electricity, while a human hour is billed once "
    "and gone \u2014 the night shift belongs to whoever never sleeps."
)

MAX_CHARS = 280


def resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("./output")


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise SystemExit(f"line is {len(LINE)} chars, over the {MAX_CHARS} limit")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
