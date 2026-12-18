"""Your Pillow Texts You at Midnight — entry for make.fun.

Writes the entry to output/entry.txt and prints it.
"""

import os

ENTRY = (
    "Pillow, 12:00 a.m.: \"You flip me to the cool side like I won't remember. "
    "We need to talk about your ex—the couch.\""
)


def main() -> None:
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
