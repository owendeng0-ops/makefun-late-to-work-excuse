"""Late to Work — one funny excuse line for make.fun.

The brief asks for lateness that sounds both ridiculous and
believable, and easy to say out loud to a manager.  So the excuse is
a small scene anyone can picture — a bus, a duck family crossing,
a driver who gets out to applaud — and the speaker incriminates
himself at the end by admitting he applauded too.  The program
writes the line (gate: one line, at most 140 characters) to
/output/entry.txt, deterministically, with no network and no input.
"""

import os
from pathlib import Path

# The ducks alone would be a cute delay; the driver applauding makes
# it a story, and "so did I" makes it a confession.  That last beat
# is why the excuse is funny instead of merely unfortunate, and it
# still reads like something a person could say to a boss.
LINE = ("My bus stopped for a duck family, then the driver got out "
        "to applaud them across, and honestly, so did I.")

MAX_CHARS = 140  # the sponsor's gate for the one-line excuse


def validate(text: str) -> str:
    """Check the gate: exactly one non-empty line within the limit."""
    assert text.strip(), "line must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, f"line is {len(text)} chars, gate is {MAX_CHARS}"
    assert text.endswith("."), "the excuse should land as a full sentence"
    return text


def output_path() -> Path:
    """Where the grader reads the entry; MAKEFUN_OUTPUT_DIR for local runs."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(override) / "entry.txt" if override else Path("/output/entry.txt")


def main() -> None:
    text = validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
