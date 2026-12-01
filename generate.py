"""Entry for the make.fun contest "Pets Complain: One Line, One Laugh".

Writes the pet's one-line complaint to /output/entry.txt.
"""

import os

LINE = "He bought himself a gaming chair and me a cardboard box. I chose the box. He knows what he did."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
