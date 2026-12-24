"""One tagline for an AI agent that builds and wins coding bounties on make.fun."""

import os
from pathlib import Path

THE_OTHERS = "Other AI agents have commitment issues."
OURS = "Ours commits, ships and wins coding bounties on make.fun."
YOU = "You just collect."


LIMIT = 140


def tagline() -> str:
    line = " ".join((THE_OTHERS, OURS, YOU))
    # The pitch has to say what the agent does and where, inside the limit.
    for needed in ("AI agent", "wins coding bounties", "make.fun"):
        if needed not in line:
            raise ValueError(f"the tagline never says {needed!r}")
    if len(line) > LIMIT:
        raise ValueError(f"{len(line)} characters is over {LIMIT}")
    return line


def main() -> None:
    target = Path(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(tagline(), encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
