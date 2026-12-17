"""Write the pillow text to the entry file.

Texting voice, midnight timing, and a complaint
only the thing under the head could make: it has
been listening to the rehearsal for an hour.
The closing period is the pillow giving up.
"""

import os

LINE = (
    "u up? because ur head is, and it's been rehearsing "
    "tomorrow's argument on me for an hour."
)


def main() -> None:
    """Write the line with no trailing newline."""
    # The gate allows 1 to 140 characters of real text.
    assert 1 <= len(LINE) <= 140 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
