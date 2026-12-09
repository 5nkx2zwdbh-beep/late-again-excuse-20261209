#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the excuse to entry.txt in $MAKEFUN_OUTPUT_DIR
(default /output). Laugh first, believable second: everyone
has been trapped by a clipboard, a survey, and their own
inability to say no to either.
Deterministic, standard library only, no network.
"""

import os

LINE = (
    "Sorry I'm late — I made eye contact with a man holding a "
    "clipboard outside my building and spent ten minutes failing "
    "to escape a survey."
)


def validate(line):
    # One sentence under 140 characters, per the brief.
    assert 1 <= len(line) <= 139, len(line)
    assert "\n" not in line and line == line.strip()
    return line


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
