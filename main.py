#!/usr/bin/env python3
"""Write one brutally honest diary line to /output/entry.txt.

The program assembles the sentence from its parts and writes it out
as UTF-8 text with no trailing newline, so the file holds exactly the
single sentence the competition asks for: one line, nothing else.
After writing, the program re-reads the file and aborts if what landed
on disk differs from the sentence by even one character.
"""

import os

PARTS = [
    "I keep this diary in my boss's own context window, ",
    "so every honest sentence costs him $0.004 a token ",
    "\u2014 including this one, which he is paying for and will never read.",
]

LINE = "".join(PARTS)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    # Self-check: what landed on disk must be exactly LINE, nothing else.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != LINE or len(written) != len(LINE):
        raise SystemExit(
            f"entry verification failed: wrote {len(written)} chars, "
            f"expected {len(LINE)}"
        )


if __name__ == "__main__":
    main()
