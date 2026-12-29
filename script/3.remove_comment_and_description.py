#!/usr/bin/env python3
import re
from pathlib import Path

DOMAIN_RE = re.compile(
    r"^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$"
)


def extract_domain(line: str) -> str | None:
    line = line.strip()
    if not line or line.startswith(("#", "//", "!")):
        return None
    token = line.split()[0].lower()
    if token.startswith("*."):
        token = token[2:]
    token = token.rstrip(".")
    if DOMAIN_RE.match(token):
        return token
    return None


def process_kind(kind: str):
    raw_dir = Path(f"../raw/{kind}/plain")
    out_dir = Path(f"../processed/{kind}")
    out_dir.mkdir(parents=True, exist_ok=True)
    if not raw_dir.exists():
        return

    for file_path in sorted(raw_dir.iterdir()):
        if not file_path.is_file():
            continue
        domains = []
        with file_path.open("r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                domain = extract_domain(line)
                if domain:
                    domains.append(domain)
        out_file = out_dir / f"domains_only_{file_path.name}.txt"
        out_file.write_text("\n".join(domains) + ("\n" if domains else ""), encoding="utf-8")


if __name__ == "__main__":
    process_kind("blocklist")
    process_kind("allowlist")