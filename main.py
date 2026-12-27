#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being
Slow on Monday.

Writes the entry line to /output/entry.txt (OUTPUT_DIR overrides
the directory for local testing). The excuse is the machine's own:
it has to convince 18 grams of beans that your Monday is worth
dying for, and they keep asking for references.
"""
import os

LINE = (
    "Sorry I'm slow: I have to convince 18 grams of beans your "
    "Monday is worth dying for, and they keep asking for references."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Read back and assert the competition gate: UTF-8 text of
    # 1-160 characters, not only white space, one line.
    with open(dest, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n"
    assert "\n" not in written.strip()
    assert 1 <= len(written.strip()) <= 160
    assert written.strip()


if __name__ == "__main__":
    main()
