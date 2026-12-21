#!/usr/bin/env python3
"""AI Stocks or Bitcoin: One Line, One Year Out.

The call: Bitcoin outperforms AI stocks over the next 12 months.
The mechanism that contradicts the headline: much of the AI boom's
revenue is circular -- a handful of giants renting chips and cloud
capacity to each other, increasingly financed on credit, so the
growth aggregate double-counts the same dollars as they loop.
Bitcoin has no earnings to restate and no capex bill coming due;
its supply is capped at 21 million coins, full stop.
"""

import os

# One line, 154 characters: both assets named, a clear winner,
# an exact margin (40 points), a horizon (12 months), the circular
# chip-credit mechanism, and the 21-million supply cap as the sting.
LINE = (
    "Bitcoin beats AI stocks by 40 points over 12 months: "
    "AI's boom is giants renting chips to each other on credit, "
    "but only 21 million coins will ever exist."
)


def main() -> None:
    # Gate checks, mirrored locally: 1-180 UTF-8 characters, and the
    # judge's first criterion -- both assets named, one clear winner.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} characters"
    assert "Bitcoin" in LINE and "AI stocks" in LINE
    assert "\n" not in LINE
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local run outside the grader sandbox: stdout still shows the entry.
        pass
    print(LINE)


if __name__ == "__main__":
    main()
