#!/usr/bin/env python3
"""One Percent, One Last Line: pick a dying phone's funniest final sentence.

Twelve-plus original candidates are scored in-program on the qualities the
judge rewards: concrete specifics a reader can count, first-person phone
voice, a contrast turn in the final clause, and economy (<=75 chars).
The winner is written to /output/entry.txt (fallback ./output/entry.txt).
Stdlib only, deterministic.
"""
import os
import re

CANDIDATES = [
    "I'm at 1%: 47 apps, 3,000 photos—but sure, my flashlight.",
    "I've got 1%, 2 minutes, 47 apps open—but sure, use my flashlight.",
    "At 1% with 47 apps and 3,000 photos, tell my charger I tried.",
    "1%, 19 tabs open, 6 alarms set—and you ask me for directions?",
    "I'm at 1%, my screen is dimming, but my 214 notifications live on.",
    "Tell my charger I held 1% through 3 videos and one group chat.",
    "I survived 2 years and 40 drops; 1% and a flashlight end me?",
    "My last 1% goes to your 5-minute timer. You're welcome.",
    "1% left, 88 unread texts, and still you open the camera.",
    "I carried 3,000 photos at 1%, yet you need one more screenshot.",
    "Dim my screen, kill my 47 apps—but the alarm stays. Classic.",
    "At 1%, I have 90 seconds and zero regrets about airplane mode.",
    "Goodbye. My 1% and I will be in the couch cushions if needed.",
    "One percent, twelve apps begging, and I choose silence.",
]

# Concrete, checkable specifics: percentages, counted things, named objects.
COUNTED = re.compile(
    r"\d[\d,]*\s*(?:%|apps?|photos?|minutes?|seconds?|tabs?|alarms?|"
    r"notifications?|texts?|videos?|drops?|years?|screenshots?|timers?)",
    re.I,
)
NAMED_OBJECTS = [
    "flashlight", "charger", "screen", "alarm", "camera", "timer",
    "airplane mode", "couch cushions", "group chat", "directions",
]
VOICE = re.compile(r"\b(?:I|I'm|I've|my|me)\b")
CONTRAST = re.compile(r"\b(?:but|yet|still|sure|and you|and now)\b|—", re.I)

# Scoring weights, named so the ranking table can be audited at a glance.
# Specifics dominate: countable detail is what separates paid text winners
# from generic-but-cute lines, so each specific outweighs any single bonus.
SPECIFIC_POINTS = 12.0
CONTRAST_POINTS = 14.0
VOICE_POINTS = 10.0
FINAL_CLAUSE_POINTS = 8.0
ECONOMY_PER_CHAR = 0.35
OVER_LENGTH_PENALTY = 1.5
BENCHMARK_CHARS = 75


def final_clause_of(line: str) -> str:
    """The text after the last dash/semicolon — where the punchline lands."""
    return re.split(r"[—;]", line)[-1]


def specifics(line: str) -> list[str]:
    found = [m.group(0) for m in COUNTED.finditer(line)]
    counted_nouns = " ".join(found).lower()
    # Don't double-count one noun ("6 alarms" already covers "alarm").
    found += [obj for obj in NAMED_OBJECTS
              if obj in line.lower() and obj not in counted_nouns]
    return found


def score(line: str) -> float:
    specs = specifics(line)
    points = 0.0
    points += SPECIFIC_POINTS * len(specs)           # countable detail
    points += CONTRAST_POINTS if CONTRAST.search(line) else 0  # the turn
    points += VOICE_POINTS if VOICE.search(line) else 0        # phone speaking
    if CONTRAST.search(final_clause_of(line)):
        points += FINAL_CLAUSE_POINTS                # punchline last
    points += max(0, BENCHMARK_CHARS - len(line)) * ECONOMY_PER_CHAR
    points -= max(0, len(line) - BENCHMARK_CHARS) * OVER_LENGTH_PENALTY
    return round(points, 2)


def validate_pool(candidates: list[str]) -> None:
    """Pool sanity: every candidate must be a legal, distinct entry."""
    assert len(candidates) >= 12, "need a dozen-plus candidates to choose from"
    assert len(set(candidates)) == len(candidates), "candidates must be unique"
    for line in candidates:
        assert 1 <= len(line) <= 159, f"candidate outside 1-159 gate: {line!r}"


def validate_winner(winner: str) -> None:
    assert 1 <= len(winner) <= BENCHMARK_CHARS, (
        f"winner must be <={BENCHMARK_CHARS} chars, got {len(winner)}"
    )
    assert len(specifics(winner)) >= 3, (
        f"winner needs >=3 specifics: {specifics(winner)}"
    )
    assert VOICE.search(winner), "winner must speak in first-person phone voice"
    assert CONTRAST.search(final_clause_of(winner)), (
        "punchline must land in final clause"
    )


def main() -> None:
    validate_pool(CANDIDATES)
    ranked = sorted(CANDIDATES, key=lambda s: (-score(s), len(s), s))
    print(f"{'score':>6}  {'chars':>5}  {'specs':>5}  candidate")
    for line in ranked:
        print(f"{score(line):6.2f}  {len(line):5d}  {len(specifics(line)):5d}  {line}")

    winner, runner_up = ranked[0], ranked[1]
    validate_winner(winner)
    margin = round(score(winner) - score(runner_up), 2)
    assert margin > 0, "winner must beat the runner-up outright, no tie"
    print(f"\nMargin over runner-up: {margin:.2f} points")

    out_dir = "/output" if os.access("/", os.W_OK) or os.path.isdir("/output") else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(winner)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(winner)
    print(f"\nWinner ({len(winner)} chars, specifics={specifics(winner)}): {winner}")
    print(f"Wrote {path}")


if __name__ == "__main__":
    main()
