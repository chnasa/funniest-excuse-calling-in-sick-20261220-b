"""One Line: The Funniest Excuse for Calling in Sick (make.fun program/v1).

Final line chosen by pairwise/ranking tournament plus judge panel:
the draft finalist drew a PERBAIKI verdict for a soft final word, while
this line ranked first with one judge and passed the panel with the
hardest final-word payoff. Writes /output/entry.txt (1-160 chars).
"""

import os

LINE = (
    "Boss, I can't come in: my stomach filed a restraining order against "
    "last night's leftovers, and I have to stay 50 feet from my own lunch."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
