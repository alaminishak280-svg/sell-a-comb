"""Sell a Comb to a Bald Man in One Line — entry program.

Writes a single sales line (at most 199 characters) to /output/entry.txt.
Deterministic, no network, no environment secrets, no model calls:
the line is a fixed string written by this program.
"""

import os

LINE = (
    "Sunscreen, $8 \u2014 for the vampire who wants to try brunch for once. "
    "SPF 100, garlic-free, no refunds after sunrise."
)


def main() -> None:
    # Gate the line the same way the sealed scorer does: UTF-8 text,
    # 1 to 199 characters, not only white space, and a single line.
    if not (1 <= len(LINE) <= 199):
        raise ValueError(f"line is {len(LINE)} characters, must be 1-199")
    if not LINE.strip() or "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
