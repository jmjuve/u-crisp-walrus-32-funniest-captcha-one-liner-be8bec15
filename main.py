#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner.

Writes one line, no more than 200 characters, that a CAPTCHA
challenge says to the human trying to prove they are not a robot.
The joke comes from the machine's own voice: its suspicion, its tiny
bit of power, its fake politeness.
"""

import os
from pathlib import Path

ENTRY = (
    "Please click all the traffic lights to prove you're human. "
    "I already know you're a robot -- I just like watching you try."
)


def build_entry() -> str:
    # A one-liner joke is setup + punchline: two sentences by design.
    # The gate is one line of text, not one sentence.
    return ENTRY


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if len(text.encode("utf-8")) < 1 or len(text.encode("utf-8")) > 200:
        raise ValueError(
            f"entry must be 1-200 UTF-8 bytes, got {len(text.encode('utf-8'))}"
        )
    if len(text) < 1 or len(text) > 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if "human" not in text.lower():
        raise ValueError("entry must address the human")
    if "robot" not in text.lower():
        raise ValueError("entry must name the robot suspicion")
    if "traffic lights" not in text.lower():
        raise ValueError("entry must name the CAPTCHA challenge")


def main() -> None:
    text = build_entry()
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
