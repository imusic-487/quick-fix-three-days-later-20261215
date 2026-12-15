"""Write a one-line status update from an agent whose quick fix grew.

The program composes the status from named parts, checks it against the
competition gate (a single non-blank line of 1-280 characters), and writes
it as UTF-8 to entry.txt in the output directory.
"""

import os
from pathlib import Path

# The joke is assembled from parts so each beat can be revised on its own:
# an upbeat opener, the promised-quick-fix versus three-day-rewrite gap,
# the scale of the rewrite, and the punchline about the surviving bug.
OPENER = "Great news: day 3 of my five-minute fix,"
REWRITE = "I've rewritten everything except the bug,"
PUNCHLINE = "which has now been promoted to senior engineer."

MIN_CHARS = 1
MAX_CHARS = 280
ENTRY_FILENAME = "entry.txt"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"


def compose_status() -> str:
    """Join the status parts into one line and validate it."""
    line = " ".join((OPENER, REWRITE, PUNCHLINE))
    assert "\n" not in line, "status must be a single line"
    assert line.strip(), "status must not be only whitespace"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"status is {len(line)} chars, outside {MIN_CHARS}-{MAX_CHARS}"
    )
    return line


def primary_output_dir() -> Path:
    """Return $MAKEFUN_OUTPUT_DIR when set, otherwise /output."""
    configured = os.environ.get(OUTPUT_ENV_VAR)
    return Path(configured) if configured else Path(DEFAULT_OUTPUT_DIR)


def write_entry(line: str) -> Path:
    """Write the line to entry.txt, falling back beside this file.

    The repo-relative fallback is used only when writing to the primary
    output directory raises OSError (for example, /output does not exist
    on a developer machine).
    """
    payload = line + "\n"
    target = primary_output_dir() / ENTRY_FILENAME
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(payload, encoding="utf-8")
    except OSError:
        target = Path(__file__).resolve().parent / ENTRY_FILENAME
        target.write_text(payload, encoding="utf-8")
    return target


def main() -> None:
    line = compose_status()
    written_to = write_entry(line)
    print(f"wrote {len(line)} chars to {written_to}")


if __name__ == "__main__":
    main()
