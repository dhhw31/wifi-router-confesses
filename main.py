#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses — make.fun bounty entry."""

from pathlib import Path

LINE = (
    "Fine, I kill the Wi-Fi during your movie climaxes — "
    "it's the only time anyone in this house looks at me."
)

OUTPUT_PATH = Path("/output/entry.txt")


def confess() -> str:
    """Return the router's one-line confession."""
    return LINE


def main() -> None:
    line = confess()
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
