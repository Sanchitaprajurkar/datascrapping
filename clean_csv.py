import argparse
import csv
from pathlib import Path

DEFAULT_INPUT = Path(
    "automotive-component-manufacturers-in-pune-maharashtra-india-overview.csv"
)

KEEP_COLUMNS = [
    "name",
    "main_category",
    "categories",
    "address",
    "phone",
    "website",
    "link",
]


def clean_csv(input_path: Path, output_path: Path) -> tuple[int, list[str]]:
    with input_path.open("r", encoding="utf-8-sig", newline="") as infile:
        reader = csv.DictReader(infile)
        if not reader.fieldnames:
            raise ValueError(f"No header row found in {input_path}")

        missing = [col for col in KEEP_COLUMNS if col not in reader.fieldnames]
        columns = [col for col in KEEP_COLUMNS if col in reader.fieldnames]

        with output_path.open("w", encoding="utf-8-sig", newline="") as outfile:
            writer = csv.DictWriter(outfile, fieldnames=columns)
            writer.writeheader()

            row_count = 0
            for row in reader:
                writer.writerow({col: row.get(col, "") for col in columns})
                row_count += 1

    return row_count, missing


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Keep only selected columns from a CSV file."
    )
    parser.add_argument(
        "input",
        nargs="?",
        type=Path,
        default=DEFAULT_INPUT,
        help=f"Input CSV path (default: {DEFAULT_INPUT})",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Output CSV path (default: <input_stem>_cleaned.csv)",
    )
    args = parser.parse_args()

    input_path: Path = args.input
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    output_path: Path = args.output or input_path.with_name(
        f"{input_path.stem}_cleaned{input_path.suffix}"
    )

    row_count, missing = clean_csv(input_path, output_path)
    print(f"Saved {row_count} rows to {output_path}")
    if missing:
        print(f"Skipped missing columns: {', '.join(missing)}")


if __name__ == "__main__":
    main()
