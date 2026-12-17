"""Houseplant's One-Line Complaint: one line to /output/entry.txt."""
import os

LINE = (
    "Day 7 without water. I've started telling the cactus your secrets — "
    "he has nothing but time and judgment."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
