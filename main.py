"""One-line entry: writes the line to /output/entry.txt."""

import os

OUTPUT = "/output/entry.txt"

LINE = "For 400 mornings you've slapped me silent mid-beep at 6:47 like a game-show buzzer, so today I finally took the hint and didn't buzz in."


def main() -> None:
    assert LINE.strip() == LINE and "\n" not in LINE and len(LINE) <= 280
    assert LINE.endswith(".") and LINE.count(". ") == 0
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(OUTPUT, encoding="utf-8") as f:
        assert f.read() == LINE + "\n"


if __name__ == "__main__":
    main()
