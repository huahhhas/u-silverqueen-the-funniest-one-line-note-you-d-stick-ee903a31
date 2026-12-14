"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes one bathroom-mirror sticky note to /output/entry.txt.
"""

import os

ENTRY = (
    "Morning, gorgeous \u2014 you're late, you're loved, and that "
    "toothpaste moustache owes rent."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert ENTRY.strip() and len(ENTRY) <= 140, len(ENTRY)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
