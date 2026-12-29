"""Write the alarm clock's one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "You call yourself a 'light sleeper' while wearing earplugs through "
    "my 6:30 screaming, so this morning I let the foam take my shift."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert LINE.endswith(".")
    assert LINE.count(".") == 1  # exactly one sentence
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    with open("/output/entry.txt", encoding="utf-8") as fh:
        assert fh.read() == LINE + "\n"


if __name__ == "__main__":
    main()
