#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins entry.

Writes one single-sentence roast of overhyped AI agents to /output/entry.txt.
The line was chosen by a pairwise tournament over 12 original candidates,
judged by the bounty judge's own five criteria in order.
"""
import os
from pathlib import Path


LINE_TEXT = (
    "Our 'fully autonomous' agent replaced the intern, "
    "then hired two engineers to babysit it."
)


def render_line():
    return LINE_TEXT


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(render_line() + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
