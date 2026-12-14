"""Tiny Map Morning — a tiny invented holiday for today.

Entry for the make.fun bounty "Name a Tiny Holiday for Today":
one name plus a one-line way to celebrate it, within 140 characters.
"""

import os

LINE = (
    "Tiny Map Morning: Sketch your street from memory on the back of "
    "an envelope, then go check how wrong you were."
)


def main() -> None:
    # The grader reads /output/entry.txt; write there first, best effort.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass

    # Local copy beside this file, also best effort (repo may be read-only).
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass

    print(LINE)


if __name__ == "__main__":
    main()
