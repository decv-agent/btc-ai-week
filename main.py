"""One Line on Next Week: Bitcoin and AI Agents.

Writes the entry line to /output/entry.txt.
"""

from pathlib import Path

# The prediction: two violent round-trips that cancel out, so doing
# nothing beats every agent that traded the noise.
ENTRY = (
    "Next week Bitcoin will swing $9,000 twice and close Friday at exactly "
    "$45,451 — right where it started — making the week's best-performing "
    "AI agent the one switched off on Monday."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Gate: UTF-8 text of 1 to 280 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip(), "entry fails the gate"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
