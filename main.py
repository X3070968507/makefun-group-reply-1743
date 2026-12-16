#!/usr/bin/env python3
"""Write one reply that ends any heated group-chat argument."""

import os

LINE = (
    "Ruling: the next reply volunteers to read this entire thread "
    "aloud at Sunday dinner, doing everyone's accents. Choose wisely."
)


def _check(line: str) -> None:
    assert line.strip(), "line must not be blank"
    assert line == line.strip(), "line must not have leading/trailing space"
    assert "  " not in line, "line must not contain double spaces"
    assert "\t" not in line, "line must not contain tabs"
    assert line[-1] in ".!?", "line must end with sentence punctuation"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert len(line.split()) <= 25, "line must be 25 words or fewer"
    assert 1 <= len(line) + 1 <= 280, "line plus newline must be 1-280 chars"
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    _check(LINE)
    text = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(LINE)


if __name__ == "__main__":
    main()
