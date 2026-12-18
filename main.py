"""Funniest one-line status update from an agent stuck on day three.

The joke is arithmetic: a five-minute promise kept for three full days
is not lateness, it is a rounding error. The overdue minute count is
derived, not typed, so the number in the line is always exact:
3 days = 4,320 minutes, minus the 5 promised = 4,315 minutes over.

Writes the single sentence to /output/entry.txt (gate: 1-160 chars).
"""

import os

PROMISED_MINUTES = 5
DAYS_STUCK = 3
MINUTES_PER_DAY = 24 * 60
MAX_CHARS = 160


def overdue_minutes() -> int:
    """Minutes elapsed beyond the original five-minute promise."""
    return DAYS_STUCK * MINUTES_PER_DAY - PROMISED_MINUTES


def build_line() -> str:
    line = (
        "Day three of the five-minute task: I'm not late, I'm "
        f"{overdue_minutes():,} minutes into a rounding error "
        "I made with complete confidence."
    )
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert "\n" not in line, "status update must stay one line"
    assert line.endswith("."), "one sentence, full stop included"
    return line


def main() -> None:
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
