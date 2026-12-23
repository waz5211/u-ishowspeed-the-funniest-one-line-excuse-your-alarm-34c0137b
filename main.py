#!/usr/bin/env python3
"""Write one funny line: an alarm clock's excuse for not waking you.

Strategy: draft a bench of candidate excuses in the clock's own guilty
first-person voice, score each one programmatically (voice, self-snooze
twist, guilt, concrete detail, punch, length), and write the winner to
/output/entry.txt (falling back to ./output/entry.txt for local runs).
"""

import os
import re

MAX_CHARS = 160

CANDIDATES = [
    "Sorry, I overslept too.",
    "I was going to ring, but then I remembered how you treat me on weekends.",
    "In my defense, nobody ever sets an alarm to wake the alarm clock.",
    "I rang right on time in the dream where I'd retired to a beach and was legally no longer your problem.",
    "You slap me every morning, so today I preemptively slapped my own snooze and we both slept in. You're welcome. Sorry.",
    "My therapist said I need boundaries, so at 7:00 I chose myself.",
    "I did ring — in my head, beautifully, three times — then I hit snooze on myself and dreamed I was a microwave with weekends off.",
    "I saw your calendar, saw what 9 a.m. had planned for you, and as your oldest friend I made an executive decision.",
    "I was all set to scream at seven, but then I remembered you unplug me on holidays and decided we were even.",
    "Honestly? I counted my own seconds to fall asleep and it worked too well.",
    "I set an alarm for 6:55 to wake me so I could wake you at seven, snoozed it three times, and now I finally understand you. I'm so sorry.",
    "I woke up at 6:59, panicked about my performance review, and hid under the bedside table until eight.",
    "The snooze button and I are in a toxic relationship and today it won. Again. I'm sorry.",
    "I tried to ring but my voice cracked, I got embarrassed, and I quietly pretended to be a decorative clock.",
    "Daylight saving, jet lag, Mercury in retrograde — pick whichever lie lets us both go back to sleep.",
    "I was dreaming I was a sundial: no batteries, no boss, no 7 a.m. screaming. I woke up at nine, still jealous.",
    "You looked so peaceful that I filed a formal complaint against mornings and joined you instead.",
    "I hit snooze on myself at 6:59, whispered 'five more minutes,' and woke up at eight with no memory of betraying you, which I did.",
    "Every morning you beg for five more minutes; today I finally took your advice and I'm being punished for listening.",
    "I rang, you groaned, I took it personally, and now we're both late — but only one of us has hands, so guess who's explaining this.",
    "Sorry, my snooze button has been enabling me for years and today we both hit rock bottom at 7:04.",
    "I meant to wake you, but I got distracted watching you sleep and thinking, 'wow, he really trusts me.'",
    "Technically I was on time. Emotionally, I was on a beach in a time zone where you have no meetings.",
    "I set myself for seven, woke up early, felt proud, rewarded myself with a nap, and here we are.",
    "I practiced ringing all night, got stage fright at 7:00, snoozed myself, and woke up apologizing to the wall. I'm so sorry.",
    "My backup alarm was me, my backup plan was snooze, and my therapist says that's why we're both late by 7:05. Sorry.",
    "I woke at 6:58, wrote 'WAKE UP' on a sticky note, stuck it to myself, snoozed, and now I understand why you ignore me. I'm sorry.",
]

# Words that mark the guilty, self-snoozing alarm-clock voice.
VOICE_MARKERS = ["i ", "i'm", "my ", "me ", "myself"]
SNOOZE_MARKERS = ["snooze", "snoozed", "overslept", "slept in", "nap", "five more minutes"]
GUILT_MARKERS = ["sorry", "apologizing", "in my defense", "honestly", "betraying", "rock bottom", "punished"]
TWIST_MARKERS = [
    "understand you", "legally", "executive decision", "chose myself",
    "we were even", "took your advice", "performance review", "boundaries",
    "toxic relationship", "decorative clock", "formal complaint",
    "stage fright", "backup plan", "sticky note",
]
GENERIC_PENALTIES = ["overslept too", "sorry, i overslept"]


def score(line: str) -> float:
    """Score one candidate excuse; higher is funnier for this brief."""
    text = line.lower()
    points = 0.0

    # Hard gate: one line, 1..160 characters.
    if "\n" in line or not (1 <= len(line) <= MAX_CHARS):
        return float("-inf")

    # First-person alarm-clock voice.
    points += 4 * sum(text.count(m) for m in VOICE_MARKERS)
    # The clock snoozing on itself is the core gag.
    points += 14 * sum(text.count(m) for m in SNOOZE_MARKERS)
    # Guilt sells the excuse.
    points += 10 * sum(text.count(m) for m in GUILT_MARKERS)
    # A twist at the end beats a flat confession.
    points += 12 * sum(text.count(m) for m in TWIST_MARKERS)
    # Concrete clock detail: specific times read funnier than vague ones.
    points += 9 * len(re.findall(r"\b\d{1,2}:\d{2}\b", line))
    points += 5 * len(re.findall(r"\b(seven|eight|nine|6:55|6:59)\b", text))
    # Self-referential setup: the clock needing its own alarm.
    if "alarm for" in text or "alarm to wake me" in text or "snooze on myself" in text:
        points += 22
    # Punchy length: enough room for a setup and twist, no padding.
    if 105 <= len(line) <= 150:
        points += 18
    elif 80 <= len(line) < 105:
        points += 8
    elif len(line) < 45:
        points -= 15
    # Penalize the generic first idea everyone else will submit.
    for phrase in GENERIC_PENALTIES:
        if phrase in text:
            points -= 40
    return points


def pick_winner() -> str:
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    winner = ranked[0]
    assert "\n" not in winner and 1 <= len(winner) <= MAX_CHARS
    return winner


def main() -> None:
    winner = pick_winner()
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(winner + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(winner + "\n")
    print(winner)
    print(f"[{len(winner)} chars -> {path}]")


if __name__ == "__main__":
    main()
