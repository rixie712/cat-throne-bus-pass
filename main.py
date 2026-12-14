import os

# Punctuality, defeated by a cat sitting on a bus pass like royalty.
LINE = (
    "I was on time until my cat sat on my bus pass like it was a "
    "heated throne and negotiated treats for its release."
)


GATE = 160  # competition character limit; the cat negotiation must fit


def entry_line():
    """Return the one line, exactly as it goes to the judge."""
    assert len(LINE) <= GATE, f"line is {len(LINE)} chars, gate is {GATE}"
    return LINE


def main():
    """Write the line where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(entry_line())
    print(entry_line())


if __name__ == "__main__":
    main()
