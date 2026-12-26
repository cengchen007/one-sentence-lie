"""One Sentence: The Lie You Tell Yourself Every Morning."""

import os

SENTENCE = "I'll just check my phone for five minutes, then I'll get up and become a person."

assert len(SENTENCE) <= 240


def entry_text() -> str:
    return SENTENCE.strip()


def main() -> None:
    text = entry_text()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
