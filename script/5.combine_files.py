#!/usr/bin/env python3
from pathlib import Path


def combine_and_remove_duplicates(directory_path: Path, output_file: Path):
    output_file.parent.mkdir(parents=True, exist_ok=True)
    if not directory_path.exists():
        print(f"Skip: {directory_path} not found")
        return

    unique_lines = set()
    for file_path in sorted(directory_path.glob("*.txt")):
        with file_path.open("r", encoding="utf-8", errors="ignore") as infile:
            for line in infile:
                entry = line.strip().lower()
                if entry and not entry.startswith(("#", "//")):
                    unique_lines.add(entry)

    sorted_lines = sorted(unique_lines)
    output_file.write_text(
        "\n".join(sorted_lines) + ("\n" if sorted_lines else ""),
        encoding="utf-8",
    )
    print(f"OK   {output_file} ({len(sorted_lines):,} unique domains)")


def main():
    for kind in ("blocklist", "allowlist"):
        combine_and_remove_duplicates(
            Path(f"../processed/{kind}"),
            Path(f"../combined/{kind}.txt"),
        )


if __name__ == "__main__":
    main()