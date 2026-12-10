#!/usr/bin/env python3
"""make.fun entry: Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one original sentence, taking the agents' side with a concrete
reason, to /output/entry.txt. Deterministic, standard-library only, no
network, no input, no randomness: the same bytes on every run.
"""

import os

ENTRY = (
    "By the end of 2027, AI agents will ship better everyday apps than "
    "humans, because they can test a hundred versions of a feature before "
    "a human team finishes its first standup."
)

MAX_CHARS = 180


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if text.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify the write round-tripped exactly: a partial or
    # truncated write must fail loudly instead of submitting a broken entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("round-trip check failed: /output/entry.txt differs from entry text")
    print(f"wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
