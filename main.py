"""One line to a boss, turned back through his own meeting minutes."""

import os

LINE = (
    "Your own minutes, item 4: 'You to decide by Friday.' "
    "Six Fridays later, I've decided for us \u2014 you're the "
    "bottleneck we keep scheduling meetings around."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
