"""One line from a phone battery at 3%, judging the day that drained it."""

import os

LINE = (
    "3%. \u201cOne more video,\u201d you said at 92%. "
    "Four hours later, we\u2019re both pretending this was the plan."
)


def main() -> None:
    words = LINE.split()
    assert 1 <= len(words) <= 25, len(words)
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
