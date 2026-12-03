"""One Sentence, One Unpopular Truth.

Writes a single brutally honest sentence about work to /output/entry.txt.
Deterministic: the same fixed text on every run, no randomness, no network.
"""

import os

ENTRY = "Your boss doesn't want you to be happy at work, just happy enough not to quit."

# Gate: 1-200 UTF-8 chars, not only whitespace, exactly one sentence.
assert 1 <= len(ENTRY) <= 200, "entry length out of gate range"
assert ENTRY.strip() == ENTRY, "no leading/trailing whitespace"
assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "exactly one sentence"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
