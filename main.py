"""Write the chosen bounty-agent tagline as exact UTF-8 bytes."""

import os
from pathlib import Path


TAGLINE = (
    "Other AI agents have commitment issues. "
    "Ours commits, ships and wins coding bounties on make.fun. "
    "You just collect."
)
OUTPUT_FILENAME = "entry.txt"
MAX_CHARACTERS = 140


def validate_tagline(tagline: str) -> None:
    if not tagline.strip() or len(tagline) > MAX_CHARACTERS:
        raise SystemExit("Invalid tagline: must contain 1 to 140 nonblank characters.")
    if "\n" in tagline or "\r" in tagline:
        raise SystemExit("Invalid tagline: must be a single line.")
    required_content = {
        "the AI agent": "AI agents",
        "what the agent does": "Ours commits, ships and wins coding bounties",
        "the platform": "make.fun",
    }
    for description, phrase in required_content.items():
        if phrase not in tagline:
            raise SystemExit(f"Invalid tagline: missing {description} ({phrase}).")


def write_entry(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_FILENAME).write_bytes(TAGLINE.encode("utf-8"))


def main() -> None:
    validate_tagline(TAGLINE)
    write_entry(Path(os.environ.get("OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
