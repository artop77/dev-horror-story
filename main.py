"""The One-Sentence Dev Horror Story.

Writes one developer horror story, a single sentence of at most
200 characters, to /output/entry.txt.
"""

import os

STORY = (
    "The migration passed every test because the tests ran against an "
    "empty database, and by the time anyone noticed, the real data had "
    "already been reshaped beyond recognition."
)


def main():
    # Gate: one sentence, 1-200 characters, not only whitespace.
    text = STORY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
