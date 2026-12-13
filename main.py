"""Write one bathroom-mirror note to /output/entry.txt.

The note is the whole entry: a single warm, funny line someone would
actually stick on the mirror for a partner to find in the morning.
"""

import os

# One line only, well inside the 140-character gate.
NOTE = (
    "Morning, love. You + toothpaste foam = still the cutest thing "
    "in this bathroom. Coffee's on; go be brilliant, I'll do the dishes."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 140, len(NOTE)
    assert "\n" not in NOTE
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(NOTE + "\n")
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(NOTE + "\n")
    print(NOTE)


if __name__ == "__main__":
    main()
