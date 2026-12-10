"""One Line, One Whole Story — make.fun entry.

Writes one line that holds a complete tiny story to /output/entry.txt
(program/v1 harness). A library book returned 14 years late — with a
note explaining a move, a marriage, and a forgetting.
"""

LINE = (
    'She returned the library book 14 years late with a note: "Sorry '
    "\u2014 I moved, married the man I was reading about, and forgot.\""
)


def main():
    text = LINE.strip()
    assert 0 < len(text) <= 240, f"entry is {len(text)} chars, gate is 1-240"
    assert "\n" not in text, "entry must be a single line"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
