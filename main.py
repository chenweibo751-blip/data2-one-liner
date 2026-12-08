"""Write the data2 renaming excuse to /output/entry.txt."""

import os

ENTRY = (
    "data was taken, data1 sounded like a sequel, and data2 won the only "
    "code review I ran: mine, at 3 a.m., after the tests were already red."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
