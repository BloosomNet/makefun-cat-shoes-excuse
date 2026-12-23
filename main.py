"""A one-line excuse for being late because the cat sat on both shoes."""

import os

LINE = "Sorry I'm late — my cat is sitting on both my shoes, warming them like tiny ovens, and staring at me like I just asked her to pay rent."


def main():
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
