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


def validate(text: str) -> str | None:
    """Return an error message when the entry text breaks a rule, else None.

    One validation path for every rule the harness states (1-280
    characters, a single line, never blank), so main() stays a thin
    writer and the rules can be unit-tested without touching the disk.
    """
    if not text:
        return "error: entry is empty"
    if len(text) > MAX_CHARS:
        return (
            f"error: entry is {len(text)} characters, over the "
            f"{MAX_CHARS}-character limit"
        )
    if text != text.strip() or "\n" in text:
        return "error: entry must be a single line"
    return None


def main() -> int:
    text = entry_text()
    if (problem := validate(text)) is not None:
        print(problem, file=sys.stderr)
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
