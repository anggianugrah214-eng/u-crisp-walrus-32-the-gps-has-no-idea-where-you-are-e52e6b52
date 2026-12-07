"""One-line GPS joke for make.fun bounty
u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.

Writes exactly one joke line, spoken in the voice of a GPS unit to a driver
who is completely lost, to /output/entry.txt.

The joke: the GPS announces arrival with total confidence, at a cornfield —
and then doubles down. The laugh is the machine's calm certainty colliding
with the wrong place: it does not apologise, it redefines arriving.
"""

import os

ENTRY = (
    "You have arrived at your destination. "
    "It is a cornfield. I have decided this counts as arriving."
)

# Phrasings a navigation unit actually says aloud.
GPS_CUES = (
    "you have arrived",
    "in ",
    "turn left",
    "turn right",
    "continue straight",
    "your destination is",
)

# The well-worn gag the judge explicitly marks down: never reuse it.
WORN_GAGS = ("recalculating", "re-calculating")


def validate(text):
    """Enforce the gate and the judge's brief before anything is written."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-empty text")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    lowered = text.lower()
    if any(gag in lowered for gag in WORN_GAGS):
        raise ValueError("entry reuses the worn recalculating gag")
    if not any(cue in lowered for cue in GPS_CUES):
        raise ValueError("entry must read as a line a GPS unit says aloud")
    if not text.endswith("."):
        raise ValueError("entry must end as one spoken sentence")
    return text


def main():
    line = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(path)
    print(line)
    print(f"chars: {len(line)}")


if __name__ == "__main__":
    main()
