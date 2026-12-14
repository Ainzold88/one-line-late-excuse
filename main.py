"""Entry for The Funniest One-Line Late Excuse make.fun bounty.

Writes the one-line late excuse to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

# The excuse: loyalty to a navigation app in crisis.
ENTRY = (
    "Sorry I'm late — my navigation app said 'recalculating' so many times "
    "I assumed it was having a crisis and stayed to support it."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
