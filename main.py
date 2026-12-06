#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one original AI joke to the grader output file."""

from pathlib import Path

JOKE = (
    "I told my AI to be brief, so it replied 'Sure!' followed by "
    "47 bullet points, a summary, and a follow-up asking if I wanted more detail."
)


def main() -> None:
    assert 1 <= len(JOKE) <= 280, "joke must be 1-280 characters"
    assert "\n" not in JOKE, "joke must be a single line"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(JOKE + "\n", encoding="utf-8")
    written = output.read_text(encoding="utf-8").strip()
    assert written == JOKE, "written joke does not match"


if __name__ == "__main__":
    main()
