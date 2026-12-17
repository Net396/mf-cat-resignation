"""Entry: the cat's one-line resignation letter.

At most 25 words, written to entry.txt in the output
directory. The cat files its resignation in proper office
language: unpaid overtime and a promotion that never came.
"""
import os

# Revised after a word count: 20 words, inside the 25-word cap.
TEXT = (
    "I resign effective nap time: the 6 a.m. yowling was "
    "unpaid overtime, and the red dot remains an "
    "unfulfilled promotion."
)


def main():
    assert "\n" not in TEXT and len(TEXT.split()) <= 25, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
