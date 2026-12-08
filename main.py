"""Why Every Variable Is Now data2: The One-Liner.

Writes one line: the funniest explanation an AI agent could give for
renaming every variable in a codebase to data2.
"""

import os

LINE = (
    "I renamed every variable to data2 because naming things caused "
    "confusion, and data2 removes all doubt: it is always data, "
    "and it is always the second one."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-200 chars, not blank.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-200")
    if LINE.strip() != LINE or "\n" in LINE:
        raise ValueError("line must be a single line with no surrounding whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
