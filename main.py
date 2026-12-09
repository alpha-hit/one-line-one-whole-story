#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun bounty entry.

Writes a single sentence that tells a whole story: a setup (214 unsent
texts, 3:12 a.m.), a turn (she finally sends one line), and a payoff (the
reply arrives before her thumb leaves the screen — he was awake, waiting,
and the dog missed her too).

Deterministic, standard library only. Writes entry.txt into
$MAKEFUN_OUTPUT_DIR (or ./entry.txt when the variable is unset).
"""

import os

LINE = (
    "Mara deleted 214 unsent texts to her ex at 3:12 a.m., typed one last "
    "line \u2014 \u2018I kept the dog\u2019 \u2014 and before her thumb left the "
    "screen, the reply lit up: \u2018Good \u2014 he missed you too.\u2019"
)


def is_one_sentence(text):
    """One sentence: exactly one terminal period, ignoring the 'a.m.'
    abbreviation, and no other sentence-ending punctuation."""
    stripped = text.replace("a.m.", "am")
    stripped = stripped.rstrip("’\"")
    return stripped.count(".") == 1 and stripped.endswith(".") \
        and "?" not in stripped and "!" not in stripped


# The three beats of the arc, each pinned so a later edit cannot drop one.
ARC_BEATS = ("214 unsent texts", "I kept the dog", "missed you too")
EXPECTED_WORDS = 38
EXPECTED_CHARS = 178


def main():
    assert is_one_sentence(LINE), "entry must be exactly one sentence"
    words = LINE.split()
    assert len(words) == EXPECTED_WORDS, f"word count {len(words)}"
    assert len(LINE) == EXPECTED_CHARS, f"char count {len(LINE)}"
    for beat in ARC_BEATS:
        assert beat in LINE, f"missing story beat: {beat}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Read-back verification: what was written is exactly the line.
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == LINE + "\n", "entry.txt round-trip mismatch"
    print(f"Wrote {path}: {len(words)} words, {len(LINE)} chars")


if __name__ == "__main__":
    main()
