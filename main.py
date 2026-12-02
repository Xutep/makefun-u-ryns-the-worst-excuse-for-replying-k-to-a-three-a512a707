#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

A deterministic, stdlib-only program for make.fun's program/v1 harness.
It writes exactly one funny one-line excuse (1-280 characters) to
/output/entry.txt, where the sealed scorer and the head-to-head AI judge
read it.

The excuse: someone poured their heart into three paragraphs, and the
reply was a single letter. The excuse is specific (three paragraphs,
read twice), vivid (an exhausted, underpaid, emotionally bankrupt
thumb), and lands like a punchline (the executive summary is "k").
"""

import os
import sys

EXCUSE = (
    "I read all three paragraphs twice, felt every word, then my thumb "
    "\u2014 tired, underpaid, emotionally bankrupt \u2014 filed the "
    "executive summary: k."
)

MAX_CHARS = 280


def entry_text() -> str:
    """Return the single-line excuse, stripped of surrounding whitespace."""
    return EXCUSE.strip()


def output_path() -> str:
    """Where the harness expects the entry.

    The grader runs the program in a sandbox with /output mounted.
    ENTRY_OUTPUT_PATH exists only so the entry can be tested locally
    without that sandbox; it is unset in the grader.
    """
    return os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")


def main() -> int:
    text = entry_text()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} characters, over the "
            f"{MAX_CHARS}-character limit",
            file=sys.stderr,
        )
        return 1
    if text != text.strip() or "\n" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
