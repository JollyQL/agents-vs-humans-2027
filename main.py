"""Write one sentence to /output/entry.txt.

Thesis: agents win not by taste but by feedback speed and lack of
attachment -- they watch where users stumble, patch overnight, and
never defend their first design.
"""

import os

LINE = (
    "By late 2027 AI agents will ship better everyday apps than humans: "
    "they watch where users stumble, patch it overnight, and never fall "
    "in love with their first design."
)


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)  # 166 characters as written
    assert LINE.endswith(".") and LINE.count(".") == 1  # one sentence
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
