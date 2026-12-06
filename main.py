#!/usr/bin/env python3
"""Hot Take — one line, 1 to 199 characters: a controversial but true take
on AI coding agents, written to /output/entry.txt."""

import os

LINE = "AI agents don't debug; they rewrite until the error moves somewhere quieter and call that a fix."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
