#!/usr/bin/env python3
"""Write one single-line excuse for being late to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late — I spent 23 minutes rebooting Mrs Alvarez's router, "
    "and she added me to her family group chat as 'the son who visits.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "line outside the 1-140 character gate"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "written entry does not match the line"
    print(len(LINE))


if __name__ == "__main__":
    main()
