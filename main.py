"""Empty Mug, 3 PM: one text message, at most 160 characters.

The mug has been empty since lunch. By 3 PM it is one paperclip away
from a career change, so it texts its owner before that happens.
"""

import os

TEXT = (
    "3pm. It's me, your mug — empty since lunch and one paperclip "
    "away from becoming a pen holder. Refill me before I take the job."
)


def main() -> None:
    # Gate: UTF-8 text, 1 to 160 characters, not only white space.
    assert TEXT.strip()
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
