"""Write the one line to a boss that would never be sent.

At most 200 characters, naming the exact moment: the renamed file,
the all-hands credit grab, and the Friday-evening fix request.
Revised after a first run so the refusal lands as the last word.
"""

import os

LINE = (
    "Per my last email — the one you renamed final_v7_REAL, presented "
    "as yours in the all-hands, then asked me to 'quickly fix' at "
    "6:04pm on Friday — no."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def main() -> None:
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()
