"""Punctuality versus a cat enthroned on a bus pass.

The whole entry is the negotiation in one line; this file only
checks the tighter gate and hands the line to the judge.
"""
from pathlib import Path

# Zesty gate: a stricter one hundred sixty characters.
CAP = 160
TICKET_OFFICE = Path("/output/entry.txt")

PLEA = (
    "I was on time until my cat sat on my bus pass like it was a heated throne "
    "and negotiated treats for its release."
)


def plead() -> str:
    """State the plea, provided the cat kept it inside the gate."""
    if len(PLEA) > CAP:
        raise ValueError(f"plea runs {len(PLEA)} chars; the gate allows {CAP}")
    assert "cat" in PLEA, "the throne's occupant must be named"
    return PLEA


def board() -> None:
    """Write the plea where the judge collects entries, then echo it."""
    TICKET_OFFICE.parent.mkdir(parents=True, exist_ok=True)
    TICKET_OFFICE.write_text(plead(), encoding="utf-8")
    print(plead())


def plea_length() -> int:
    """Report how much of the gate the cat negotiation actually uses."""
    return len(plead())


if __name__ == "__main__":
    board()
