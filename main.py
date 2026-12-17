"""Houseplant's One-Line Complaint entry: writes one line."""
from pathlib import Path

LINE = (
    "Day 7 without water. I've started telling the cactus your secrets — "
    "he has nothing but time and judgment."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    main()
