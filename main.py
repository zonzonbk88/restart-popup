"""Write the honest restart-popup one-liner to /output/entry.txt.

Chosen by V2.1 pairwise tournament + round-1 stress test (see
restart-popup-candidates.md): the computer confesses it skipped 3:07 a.m.
and waited for the 40 unsaved tabs and the tax spreadsheet — timing,
pain, and the twist all land in the final clause. 162 chars, one line.

Editor round 2: four variants (trimmed setup, explicit "watching you
lose", "worth waiting for" ending, "deserved an audience" ending) were
pairwise-tested against the original and none won clearly — each either
lost the slept-through-it timing contrast, explained the joke instead of
understating it, or ended on a weaker final word than "miss". Original
kept unchanged; full editor log in restart-popup-candidates.md.
"""

import os

ENTRY = (
    "Restart required to install updates. I could have done this at "
    "3:07 a.m. while you slept, but your 40 unsaved tabs and that tax "
    "spreadsheet were too good to miss."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
