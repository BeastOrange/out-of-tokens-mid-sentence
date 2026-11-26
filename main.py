from pathlib import Path

ENTRY = "Error: The rest of your sentence was sold to pay for this error message."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_file = output_dir / "entry.txt"
    entry_file.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
