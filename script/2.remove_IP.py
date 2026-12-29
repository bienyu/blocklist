#!/usr/bin/env python3
import re
from pathlib import Path

HOST_LINE_RE = re.compile(r"^(?:0\.0\.0\.0|127\.0\.0\.1)\s+([^\s#]+)")
DOMAIN_RE = re.compile(
    r"^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$"
)


def extract_domains(input_file: Path, output_file: Path):
    domains = []
    with input_file.open("r", encoding="utf-8", errors="ignore") as infile:
        for line in infile:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            match = HOST_LINE_RE.match(line)
            if not match:
                continue
            domain = match.group(1).lower().lstrip("*.").rstrip(".")
            if domain in ("localhost", "localhost.localdomain", "local", "broadcasthost"):
                continue
            if DOMAIN_RE.match(domain):
                domains.append(domain)

    output_file.write_text(
        "\n".join(domains) + ("\n" if domains else ""),
        encoding="utf-8",
    )


def main():
    raw_dir = Path("../raw/blocklist/hosts")
    out_dir = Path("../processed/blocklist")
    out_dir.mkdir(parents=True, exist_ok=True)

    if not raw_dir.exists():
        print(f"Skip: {raw_dir} not found")
        return

    for input_file in sorted(raw_dir.iterdir()):
        if not input_file.is_file():
            continue
        output_file = out_dir / f"domains_only_{input_file.name}.txt"
        extract_domains(input_file, output_file)
        print(f"OK   {output_file.name}")


if __name__ == "__main__":
    main()