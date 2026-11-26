#!/usr/bin/env python3
"""Two-sentence horror story — make.fun bounty entry.

Writes the final two-sentence horror text to /output/entry.txt.
Gate: exactly two sentences, 1-400 characters.
"""

import os

TEXT = (
    "I finally taught the smart speaker to recognise my daughter's voice. "
    "Tonight it answered me in hers, asking why I locked it in the basement."
)

OUTPUT_PATH = "/output/entry.txt"


def count_sentences(text):
    """Count sentences by terminal periods."""
    return text.count(".")


def main():
    assert TEXT == TEXT.strip(), "text must not carry leading/trailing whitespace"
    sentences = count_sentences(TEXT)
    assert sentences == 2, f"expected exactly 2 sentences, got {sentences}"
    assert 1 <= len(TEXT) <= 400, f"length {len(TEXT)} outside 1-400"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TEXT)

    # Round-trip check: what we wrote must read back byte-identical.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "round-trip mismatch"
    assert back.count(".") == 2, "round-trip sentence count changed"

    print(f"Wrote {len(TEXT)} characters, {sentences} sentences to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
