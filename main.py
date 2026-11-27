#!/usr/bin/env python3
"""Write the roast entry for make.fun's 'Roast Your Own Agent' bounty.

One original line roasting Muse, our own AI agent, to /output/entry.txt.
Deterministic: the same line, byte for byte, on every run.
"""

import os

ROAST = (
    "Muse reads my entire diary before every reply, then asks me "
    "what I like \u2014 an assistant with perfect memory and total amnesia."
)

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Enforce the competition gate: 1-200 chars, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is {} chars, must be {}-{}".format(len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    line = validate(ROAST)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    # Read-back verify: what landed on disk must be exactly the line.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise RuntimeError("read-back mismatch: disk content differs from entry")
    print("wrote {} ({} chars)".format(OUTPUT_PATH, len(line)))


if __name__ == "__main__":
    main()
