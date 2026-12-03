#!/usr/bin/env python3
"""The One Percent Excuse: writes the laptop's final line.

The laptop speaks in its own voice as it dies at one percent: it held on
just long enough to send Nate's boss the 3:07 a.m. email that starts
"I quit", then took all 63 of his unsaved tabs with it. One named user,
one exact time, one counted loss, one irreversible act — in a single line.
The em dash keeps the turn in one breath; no second sentence pays it off.
Stdlib only; no network.
"""
import os

ENTRY = (
    "Nate, I held on at 1% just long enough to send your boss the "
    "3:07 a.m. email that starts 'I quit' \u2014 then I took all 63 of "
    "your unsaved tabs with me. Bye."
)


def main() -> None:
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        raise SystemExit("entry must be 1-200 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
