"""Late Again entry: one believable excuse, under 140 characters."""

import os

EXCUSE_LINE = (
    "Traffic was fine — I spent ten minutes in the driveway "
    "choosing a podcast for a six-minute drive."
)


def run() -> None:
    # One sentence only: the em dash carries the pause, not a second stop.
    assert len(EXCUSE_LINE) < 140 and EXCUSE_LINE.count(".") == 1
    # The scoring sandbox starts at /, so honour its output-directory variable.
    output_file = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt")
    with open(output_file, "w", encoding="utf-8", newline="\n") as target:
        target.write(EXCUSE_LINE + "\n")


if __name__ == "__main__":
    run()
