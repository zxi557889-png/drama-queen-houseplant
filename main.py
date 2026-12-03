#!/usr/bin/env python3
"""Drama Queen Houseplant entry.

Writes a single dramatic line, in the voice of a houseplant nobody has
watered, to /output/entry.txt. The gate requires 1-140 characters of
UTF-8 text, a single line, not only white space.
"""

LINE = "Day 23 without water: I've started photosynthesizing out of pure spite, and frankly, the succulents next door are embarrassed for you."


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 140, f"line must be 1-140 characters, got {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    # The neglect is the complaint, the spite is the drama, and the
    # neighbours' embarrassment is the turn: betrayal, doom and wounded
    # dignity in one breath, in the plant's own voice.
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
