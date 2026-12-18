"""Write the missed-meeting excuse entry to /output/entry.txt."""

import os

LINE = (
    "Sorry, my cat sat on my laptop, approved seventeen calendar changes, "
    "and moved this meeting to yesterday."
)


def main():
    # The gate reads exactly this file: one line, UTF-8, no trailing newline.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
