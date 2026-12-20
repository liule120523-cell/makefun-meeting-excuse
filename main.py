"""The Funniest Excuse for Missing a Meeting.

Writes one English sentence, at most 20 words and 150
characters, to entry.txt in the output directory: an excuse an
employee could actually say to their boss after forgetting an
important meeting.

Craft, from this bounty's judge brief (humor first, then
originality, then natural delivery; a surprising twist or sharp
punchline that lands on the first read; no recycled traffic or
dog-ate-my-homework cliche; one crisp sentence with no preamble)
and the visible titles in this crowded field of 12,720 entries
(meeting-about-cutting-meetings, future me quit, joined the
wrong meeting, rehearsed the entrance, reminded everyone else
and imaginary approval are saturated; full texts are withheld,
so only titles and the brief were used): the excuse trusts one
specific liar, a calendar that said "free" at 10, over three
escalating witnesses -- the boss, the invite itself, and
fourteen panicked messages. The number does the damage: one
missed message is an accident, fourteen ignored ones is a
confession, and the deadpan ranking of a calendar above the
boss is the twist a real employee could say out loud.
"""

import os
from pathlib import Path

MAX_WORDS = 20
MAX_CHARS = 150

# The witnesses the calendar outranked, in rising order, so the
# sentence can be checked rather than trusted: the boss first,
# then the invite, then the fourteen messages that prove the
# meeting was impossible to miss honestly.
WITNESSES = ("you", "the invite", "fourteen panicked messages")
MEETING_HOUR = 10
IGNORED_MESSAGES = 14

ENTRY = (
    "Sorry, my calendar said 'free' at 10, so I believed it "
    "over you, the invite, and fourteen panicked messages."
)


def validate(entry: str) -> str:
    """Return the entry unchanged, or fail before anything is written."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 150 characters")
    if "\n" in entry:
        raise ValueError("entry must be one line")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must have no stray spacing")
    # One sentence only, per the brief: a single full stop at the
    # end, and the word count inside the 20-word cap.
    if not entry.endswith(".") or entry.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    words = entry.replace(",", " ").replace(".", " ").split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError("entry must be at most 20 words")
    # The apology and the liar come first, so it sounds like
    # something said to a boss, not a preamble about one.
    if not entry.startswith("Sorry, my calendar said 'free' at 10,"):
        raise ValueError("entry must open with the calendar's lie")
    if f"at {MEETING_HOUR}," not in entry:
        raise ValueError("entry must name the meeting hour")
    if entry.count("'free'") != 1:
        raise ValueError("the calendar lies exactly once")
    # The three witnesses in rising order, ending on the number:
    # fourteen ignored messages is the punchline, so it lands
    # last with nothing after it to explain the joke away.
    positions = [entry.index(witness) for witness in WITNESSES]
    if positions != sorted(positions):
        raise ValueError("witnesses must rise: boss, invite, messages")
    if not entry.endswith("fourteen panicked messages."):
        raise ValueError("entry must end on the fourteen messages")
    if IGNORED_MESSAGES != 14 or "fourteen" not in entry:
        raise ValueError("the ignored-message count must stay fourteen")
    # No saturated angle from the visible field: no meeting about
    # meetings, no future self, no wrong room, no rehearsal.
    for stale in ("future", "wrong meeting", "rehearsed", "traffic"):
        if stale in entry.lower():
            raise ValueError(f"entry must avoid the stale angle {stale!r}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
