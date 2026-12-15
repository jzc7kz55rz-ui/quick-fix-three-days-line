"""Quick-fix one-liner, written to the judge's entry file."""
from pathlib import Path

LINE = "Quick fix update: day three, 214 files changed, the button works, and I've renamed the rewrite 'the original plan' so nobody panics."
LIMIT = 280  # characters


def checked_line():
    value = LINE.strip()
    if not 1 <= len(value) <= LIMIT:
        raise ValueError("line outside the gate")
    return value


def emit():
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(checked_line(), encoding="utf-8")


if __name__ == "__main__":
    emit()
