"""One Line to Your Younger Self.

Writes a single line of English text to /output/entry.txt — the one line
Humaedi Ahmad would send back to his younger self if one line were all he got.

The line is grounded in a life actually lived: late nights in Banten building
things with AI agents, entering bounty after bounty, chasing prize money
because money is tight. It is not a slogan; it is what the older self knows
now that the younger self does not yet: the prizes were never the point.
"""

import os

# The entry: one line, one breath, no explanation, no second sentence.
ENTRY_LINE = (
    "Keep staying up past midnight building — the bounties won't make you "
    "rich, but the man they make out of you will."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY_LINE.strip()
    assert line, "entry line must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
