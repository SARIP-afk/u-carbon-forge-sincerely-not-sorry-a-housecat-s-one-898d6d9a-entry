"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the one-line apology to /output/entry.txt (via MAKEFUN_OUTPUT_DIR).
Pure stdlib; deterministic output.

The line (156 chars, one sentence): a housecat apologises for knocking a
full cup of coffee onto a keyboard, takes no real blame, and reframes the
spill as a group project -- the human put a steaming cup on the cat's
sunbeam and a warm keyboard under its paws.
"""

import os

LINE = (
    "Sorry about the coffee on your keyboard, but you put a steaming cup "
    "on my sunbeam and a warm keyboard under my paws, so consider this "
    "spill a group project."
)


def main() -> None:
    # Gate: the scorer only accepts UTF-8 text of 1-200 chars, not only
    # whitespace. Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line is blank"
    assert LINE.count(".") == 1, "line must be one single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
