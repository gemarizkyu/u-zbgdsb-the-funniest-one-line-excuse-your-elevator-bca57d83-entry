"""Write one excuse from an elevator stopped between floors.

The competition gate reads /output/entry.txt and accepts UTF-8 text of
1 to 160 characters. This program writes exactly one such line: the
elevator, in its own first-person voice, explaining why it stopped
between floors, with one concrete petty grudge and the laugh kept
for the back half of the line.
"""

from pathlib import Path

# The excuse itself. The elevator is not broken; it is offended. Its
# load plate is printed right there on the wall, the piano is plainly
# not eight persons, and the load sensor noticed everything.
TEXT = (
    "I stopped between 3 and 4 because my plate says 8 persons or "
    "630 kilos, and the man with the upright piano pressed 12 like "
    "my load sensor wouldn't notice."
)

LIMIT = 160


def check(text: str) -> str:
    """Hold the line to the gate: one line, non-blank, within LIMIT."""
    if not text.strip():
        raise ValueError("the elevator must actually say something")
    if "\n" in text or "\r" in text:
        raise ValueError("one line only, no second thoughts")
    if len(text) > LIMIT:
        raise ValueError(f"line is {len(text)} characters, over {LIMIT}")
    return text


def main() -> None:
    text = check(TEXT)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
