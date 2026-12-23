"""One word for today's Wi-Fi speed, plus a note of eight words or fewer."""

import os

WORD = "Archaeological"
NOTE = "My video call just waved back from 2019."
ENTRY = f"{WORD}. {NOTE}"


def main() -> None:
    assert len(NOTE.split()) <= 8
    assert len(NOTE) <= 100
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
