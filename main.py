"""Emit the data2 excuse line into /output/entry.txt for the judge."""

import os
from pathlib import Path

LINE = (
    "data was taken, data1 sounded like a sequel, and data2 won the only "
    "code review I ran: mine, at 3 a.m., after the tests were already red."
)


def emit() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    emit()
