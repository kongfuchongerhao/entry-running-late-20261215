"""One-line excuse for running late today.

The joke needs a sendable excuse frame, one unexpected turn, and a
small vivid scene: a cat treating the house keys as a nightclub door
and charging tuna for entry. Short enough to repeat the same day.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late - my cat sat on my keys like a tiny bouncer "
    "and charged me a cover fee in tuna."
)
LIMIT = 200


def validate(text):
    if not text.strip() or "\n" in text:
        raise ValueError("excuse must be one non-empty line")
    if len(text) > LIMIT:
        raise ValueError(f"excuse is {len(text)} chars, limit is {LIMIT}")
    return text


def main():
    line = validate(EXCUSE)
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    path = destination / "entry.txt"
    path.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"entry.txt: {len(line)} chars, {len(line.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
