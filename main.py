"""Write the alarm clock's one-sentence excuse to /output/entry.txt.

The grader runs this file as python3 -P -s /bot/main.py, which leaves
this folder off sys.path, so the folder is inserted by hand before the
sibling import below. Standard library only; no network, no
subprocess, nothing deleted, no credentials read.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from line import LINE

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def check(line):
    """Refuse to ship anything the sealed gate or the brief rejects."""
    assert line == line.strip(), "no leading or trailing whitespace"
    assert 1 <= len(line) <= MAX_CHARS, "gate allows 1 to 280 characters"
    assert "\n" not in line and "\r" not in line, "one line only"
    assert line.isascii(), "plain ASCII keeps the byte count honest"
    assert line.endswith("."), "the sentence closes with a full stop"
    assert line.count(".") == 1, "exactly one sentence, no stapled extras"
    assert "!" not in line and "?" not in line, "no second sentence hiding"
    assert "  " not in line, "single spaces, so the byte count stays lean"
    # Guard the scoring details, not just the form: the exact snooze
    # cadence, the insult, and the appliance the laugh lands on. A
    # future edit that drops any of them should fail here, loudly,
    # instead of quietly shipping a blander sentence.
    for slap in ("6:09", "6:18", "6:27"):
        assert slap in line, "keep the nine-minute slap cadence"
    assert "unreliable" in line, "keep the insult that justifies it"
    assert line.endswith("to the microwave."), "land on the microwave"


def main():
    check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: an exact win-rate tie goes to the smaller
    # text, so the file holds the 131 characters and nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
