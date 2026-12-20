"""A belated-birthday confession in a single line.

The joke is not that the date slipped my mind. It is that being
organised early created a second, much more embarrassing problem.
"""

from pathlib import Path


def excuse() -> str:
    opening = "I didn't forget — I bought your gift early,"
    escalation = "hid it so well I bought a replacement,"
    confession = (
        "and I'm now too embarrassed to admit "
        "I don't know which of the two this is."
    )
    return " ".join((opening, escalation, confession))


def main() -> None:
    line = excuse()
    assert "\n" not in line
    assert 1 <= len(line) <= 200

    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
