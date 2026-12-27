"""Emit the single-line answer for the song-on-repeat prompt.

The finished sentence is assembled from small named fragments so the
wording stays easy to audit piece by piece before it is written out.
"""

from pathlib import Path

# Opening beat: whose record, and which track keeps coming back.
ARTIST_AND_TRACK = "Frank Ocean's 'Pink + White'"

# Middle beat: how long this habit has lasted and when it happens.
LATE_NIGHT_HABIT = "three years of 2 a.m. headphones"

# Turning point: the tiny detail the narrator keeps rewinding to hear.
HIDDEN_DETAIL = "looping the last chorus to catch Beyoncé humming underneath it"

# Closing feeling: why that faint hum matters more than the song itself.
QUIET_COMPANIONSHIP = "so faint it feels like someone else is awake too"


def compose_answer() -> str:
    """Join the fragments with the punctuation the sentence needs."""
    opening = f"{ARTIST_AND_TRACK} — {LATE_NIGHT_HABIT}, "
    closing = f"{HIDDEN_DETAIL}, {QUIET_COMPANIONSHIP}."
    return opening + closing


def guard_answer(candidate: str) -> None:
    """Refuse anything that is not exactly one short, non-empty line."""
    assert candidate.strip(), "answer must not be blank"
    assert "\n" not in candidate, "answer must stay on a single line"
    assert len(candidate) <= 200, "answer must fit within 200 characters"


def main() -> None:
    answer = compose_answer()
    guard_answer(answer)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(answer + "\n", encoding="utf-8")
    print(answer)
    print(f"characters: {len(answer)}")


if __name__ == "__main__":
    main()
