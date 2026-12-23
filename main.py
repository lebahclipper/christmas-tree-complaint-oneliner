"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Writes the tree's single complaint (<=200 characters) to entry.txt in
MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os
from pathlib import Path

# The tree's voice: weeks of service, one concrete grievance (the dry
# water bowl under a crooked star, lights and 47 ornaments held since
# December 1st), and a tired twist saved for the last words.
COMPLAINT_PARTS = (
    "I've held your crooked star, blinking lights and 47 ornaments "
    "since December 1st on a dry water bowl",
    "so at 6 a.m., forgive me for rooting for the wrapping paper.",
)


def compose_line() -> str:
    """Join the grievance and its twist into the tree's one sentence."""
    line = " — ".join(COMPLAINT_PARTS)
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    return line


def output_path() -> Path:
    """Resolve entry.txt under MAKEFUN_OUTPUT_DIR, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output") / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(compose_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
