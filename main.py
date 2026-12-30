"""The Tube Man Defence.

One sentence only, spoken by the bus itself, explaining why it drove
right past the stop while the rider stood there waving.
"""

import os

SENTENCE = (
    "I saw you waving, I swear, but you were doing the exact same "
    "floppy-armed wave as the inflatable tube man outside the car wash "
    "on my route, and I have never once stopped for him either."
)


def validate(sentence: str) -> str:
    """Guard the gate rules: UTF-8 text, 1-280 chars, exactly one sentence."""
    text = sentence.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a full stop")
    return text


def main() -> None:
    text = validate(SENTENCE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    print(f"({len(text)} characters, one sentence)")


if __name__ == "__main__":
    main()
