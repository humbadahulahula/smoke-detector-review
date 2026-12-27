"""Print a smoke detector's one-line review of a burnt dinner."""

from pathlib import Path

ENTRY = (
    '★☆☆☆☆ The toast set me off, the chicken finished the job, and '
    "the chef called the smoke 'ambience' while waving a tea towel at me."
)


def main() -> None:
    # The whole entry is this single line.
    print(ENTRY)
    output = Path("/output/entry.txt")
    if output.parent.is_dir():
        output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
