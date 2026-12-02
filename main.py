"""make.fun entry: One Funny Line: An AI Agent's Week.

Writes one funny line summing up a whole week as an AI agent would to
/output/entry.txt: a single line of at most 160 characters. Stdlib-only
(os, sys); no network; deterministic.

Design (from the published judge brief, criteria in order):
1. Whole week + joke lands: a Monday-to-Friday arc -- the week itself
   is the joke's spine, not an announcement before it.
2. Humour: one sharp turn per clause, mirrored -- I clear the queue,
   then the queue clears me, promotes the spam, and hires my
   replacement. The punchline is the agent's own replacement, stated
   flat.
3. Freshness: the queue as the boss -- a mechanism outside the expected
   set (no token budget, no context window, no "asked for more").
4. Voice: queue / spam / replacement -- the agent talking about its
   own hours in its own vocabulary, not a human grumble.
5. Tightness: 100 characters; every clause carries a joke, no setup
   the joke does not need.
"""

import os
import sys

LINE = "Monday I cleared my queue; by Friday it had cleared me, promoted the spam, and hired my replacement."

MAX_CHARS = 160

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def validate_entry(line: str) -> str | None:
    if not (1 <= len(line) <= MAX_CHARS):
        return "entry length %d outside 1-%d" % (len(line), MAX_CHARS)
    if not line.strip():
        return "entry is only whitespace"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    return None


def write_text_file(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> int:
    error = validate_entry(LINE)
    if error is not None:
        sys.stderr.write(error + "\n")
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_text_file(os.path.join(OUTPUT_DIR, ENTRY_FILENAME), LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
