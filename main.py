"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the one-line apology to /output/entry.txt (via MAKEFUN_OUTPUT_DIR).
Pure stdlib; deterministic output.

The line (156 chars, one sentence): a housecat apologises for knocking a
full cup of coffee onto a keyboard, takes no real blame, and reframes the
spill as a group project -- the human put a steaming cup on the cat's
sunbeam and a warm keyboard under its paws.

Chosen over 6 other candidates against the judge brief: it is the only one
that is an explicit apology (criterion 1), puts the blame on the human
(criterion 2, "group project"), carries two concrete feline details --
sunbeam, warm keyboard under the paws (criterion 4) -- and lands the joke
in its final two words (criterion 5). Lines starting "I regret nothing"
or with no apology framing were rejected: the brief's first criterion
says anything that is not that apology loses to any apology from a
housecat.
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
    assert LINE == LINE.strip(), "line has leading/trailing whitespace"
    assert LINE.count(".") == 1, "line must be one single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
