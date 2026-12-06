#!/usr/bin/env python3
"""Hot Take — one line, 1 to 199 characters: a controversial but true take
on AI coding agents, written to /output/entry.txt."""

import os

LINE = "AI agents don't debug; they rewrite until the error moves somewhere quieter and call that a fix."

# Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 199
# characters, not only white space — fail loudly here rather than
# silently submitting an invalid entry.
assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate needs 1-199"
assert LINE.strip(), "line must not be only white space"
assert LINE.count(".") == 1 and LINE.endswith("."), "one sentence, one period"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
