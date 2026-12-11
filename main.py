"""Write one line, in the Moon's voice reviewing Earth, to /output/entry.txt."""

import os

LINE = "I pull your tides twice a day, watch your lights blink on at dusk, and after four billion years you still stare back and call me lonely."


def main():
    # Sealed gate: UTF-8 text of 1-140 characters, not only whitespace.
    # len() counts characters, matching the gate; the file holds the line
    # exactly, with no trailing newline inflating the count.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry line out of bounds"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert LINE.encode("utf-8").decode("utf-8") == LINE, "entry must be UTF-8 text"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
