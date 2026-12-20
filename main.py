"""Write the one-line alarm clock review to /output/entry.txt."""

import os

ENTRY = (
    "★★★★★ A glowing bedside landlord: at 6:30 it evicts me from sleep, "
    "then rents it back nine minutes at a time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
