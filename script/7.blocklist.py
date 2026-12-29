#!/usr/bin/env python3
from pathlib import Path


def load_domains(path: Path) -> set[str]:
    if not path.exists():
        return set()
    domains = set()
    with path.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            d = line.strip().lower()
            if d and not d.startswith(("#", "//")):
                domains.add(d)
    return domains


def main():
    blocklist_path = Path("../combined/blocklist.txt")
    allowlist_path = Path("../combined/allowlist.txt")
    output_dir = Path("../output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "blocklist.txt"

    block_domains = load_domains(blocklist_path)
    allow_domains = load_domains(allowlist_path)
    final_domains = sorted(block_domains - allow_domains)

    output_path.write_text(
        "\n".join(final_domains) + ("\n" if final_domains else ""),
        encoding="utf-8",
    )
    print(
        f"Blocklist: {len(block_domains):,} | "
        f"Allowlist: {len(allow_domains):,} | "
        f"Removed: {len(block_domains & allow_domains):,} | "
        f"Final: {len(final_domains):,} -> {output_path}"
    )


if __name__ == "__main__":
    main()