"""One-line excuse for forgetting a password again, with a personal detail."""

import os

ENTRY = (
    "I wrote the new one on a sticky note, stuck it to the monitor, "
    "then deep-cleaned my desk like a responsible adult."
)
LIMIT = 140


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
