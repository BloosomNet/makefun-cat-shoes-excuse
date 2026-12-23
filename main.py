"""A one-line excuse for being late because the cat sat on both shoes.

Entry for the make.fun cat-shoes excuse bounty. Running this module
prints the single entry line and, when possible, also writes it to
/output/entry.txt for the bounty runner to collect.
"""

import os

# Bounty gate: the entry line must stay under 159 characters.
LINE = "Sorry I'm late — my cat is sitting on both my shoes, warming them like tiny ovens, and staring at me like I just asked her to pay rent."
assert len(LINE) < 159, f"entry line too long: {len(LINE)} >= 159"


def main():
    """Print the entry line and mirror it to /output/entry.txt."""
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Output directory is best-effort; stdout is the entry itself.
        pass


if __name__ == "__main__":
    main()
