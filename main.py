"""One-line entry for make.fun: The Comment Above the Code.

Prints the line and writes the identical line to /output/entry.txt.
"""

import os

LINE = "// This function returns the right answer for the wrong reason, and the wrong reason is load-bearing."
MAX_CHARS = 200


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"LINE must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Round-trip check: what landed on disk must be byte-identical to LINE.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match LINE"


if __name__ == "__main__":
    main()
