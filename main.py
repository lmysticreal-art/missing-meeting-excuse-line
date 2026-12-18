"""Write one excuse for missing a meeting to /output/entry.txt.

Final entry: the mirror accepted the resignation. Chosen over the
couch-outvoted-the-family runner-up because the twist escalates past
the apology itself and the mirror-as-boss scene is fresher.
Gate: UTF-8 text, 1-150 characters, one English sentence, at most 20 words.
"""

import os

ENTRY = (
    "Sorry I missed the 2pm: I rehearsed my apology in the mirror "
    "for 20 minutes, and it accepted my resignation."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 150
    assert len(ENTRY.split()) <= 20
    assert "\n" not in ENTRY
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
