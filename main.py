"""Emit the one-line review for this bounty entry.

The grading harness runs this module and then inspects a single
text file, so the whole job here is: pick the right destination
directory, make sure it exists, and drop the review line into it.
"""

import os
from pathlib import Path

# The review itself, exactly as it should be read by the judges.
REVIEW = (
    "2 stars: He hoards 847 healing potions and zero courage. "
    "I keep dying with a full inventory like a dragon guarding soup. "
    "Would not be controlled again."
)

# Environment variables the harness may use to redirect output,
# checked in priority order before falling back to the default.
ENV_KEYS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")
FALLBACK_DIR = "/output"
TARGET_NAME = "entry.txt"


def destination() -> Path:
    """Resolve where entry.txt belongs for this run."""
    for key in ENV_KEYS:
        configured = os.environ.get(key, "").strip()
        if configured:
            return Path(configured)
    return Path(FALLBACK_DIR)


def main() -> None:
    folder = destination()
    folder.mkdir(parents=True, exist_ok=True)
    # One line, UTF-8, trailing newline; nothing else is written.
    (folder / TARGET_NAME).write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
