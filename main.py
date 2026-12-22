"""Write the nineteenth reserve one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "My tailor read your text, sewed 'reply pending' into my suit lining, "
    "and now every fitting ends with a moment of silence."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
