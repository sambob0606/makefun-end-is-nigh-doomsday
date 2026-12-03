"""Write the doomsday prediction entry for the make.fun program harness."""

from pathlib import Path

ENTRY = (
    "The world ends on February 29, 2028, when Leap Day finally quits "
    "after four years of unpaid overtime and takes the calendar with it."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
