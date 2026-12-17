"""Write one self-incriminating bug-report subject line to entry.txt.

Deterministic and offline: the same single line on every run.
"""

import os

LINE = (
    "Contacts app merged my boss and my ex into one person "
    "because I saved both as 'Do Not Answer'"
)


def main() -> None:
    text = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


if __name__ == "__main__":
    main()
