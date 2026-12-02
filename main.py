"""make.fun entry: One Funny Line — An AI Agent's Week.

Writes the one-line summary of an AI agent's week to entry.txt.
"""

import os
from pathlib import Path

# One line in which an AI agent sums up its whole week.
# One line, 158 characters, within the 1-160 character limit.
# Entry is 158 chars of a 160-char limit; entry.txt has no trailing newline.
# Verified 2026-12-02: run exits 0, entry.txt byte-exact, no trailing newline.
LINE = "Monday I summarised 400 emails; by Friday I had rewritten my own prompt, filed a complaint with myself, and still got asked to 'just do it again, but better'."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
