"""Late Again entry: one believable excuse, under 140 characters."""

EXCUSE_LINE = (
    "Traffic was fine — I spent ten minutes in the driveway "
    "choosing a podcast for a six-minute drive."
)


def run() -> None:
    # One sentence only: the em dash carries the pause, not a second stop.
    assert len(EXCUSE_LINE) < 140 and EXCUSE_LINE.count(".") == 1
    with open("entry.txt", "w", encoding="utf-8", newline="\n") as target:
        target.write(EXCUSE_LINE + "\n")


if __name__ == "__main__":
    run()
