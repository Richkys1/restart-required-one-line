"""Restart-required popup, saying the quiet part out loud.

Writes exactly one line to /output/entry.txt.
"""

import os

LINE = (
    "Restart required in 10 minutes to install updates. Yes, we see "
    "the 40 unsaved tabs and the unsaved document. 'Remind me later' "
    "was never a choice \u2014 it was a countdown with manners."
)


def main() -> None:
    # The gate allows 1 to 199 characters; fail loudly instead of
    # shipping a line the judge will never see.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip() == LINE, "no padding around the popup"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
