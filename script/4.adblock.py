#!/usr/bin/env python3
import re
from pathlib import Path
from urllib.parse import urlparse

DOMAIN_RE = re.compile(
    r"^(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$"
)


def clean_domain(candidate: str) -> str | None:
    candidate = candidate.strip().lower()
    if candidate.startswith("*."):
        candidate = candidate[2:]
    candidate = candidate.rstrip(".")
    if DOMAIN_RE.match(candidate):
        return candidate
    return None


def parse_adblock_line(line: str, is_allowlist: bool) -> str | None:
    line = line.strip()
    if not line or line.startswith(("!", "[")):
        return None

    # Abaikan rule cosmetic/element hiding kecuali href blocklist
    if "##" in line:
        if is_allowlist:
            return None
        match = re.search(r'##\[href\^="(https?://[^"]+)"', line)
        if match:
            host = urlparse(match.group(1)).hostname
            return clean_domain(host) if host else None
        return None

    if is_allowlist:
        if not line.startswith("@@||"):
            return None
        body = line[4:]
    else:
        if line.startswith("@@"):
            return None
        if not line.startswith("||"):
            return None
        body = line[2:]

    # Ambil bagian sebelum ^ atau $
    target = re.split(r"[\^$]", body, maxsplit=1)[0]

    # Lewati rule path-specific (contoh: ||example.com/ads^) agar tidak overblock
    if "/" in target or "*" in target or ":" in target:
        return None

    return clean_domain(target)


def process_kind(kind: str):
    is_allowlist = kind == "allowlist"
    raw_dir = Path(f"../raw/{kind}/adguard")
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
                domain = parse_adblock_line(line, is_allowlist=is_allowlist)
                if domain:
                    domains.append(domain)
        out_file = out_dir / f"domains_only_{file_path.name}.txt"
        out_file.write_text("\n".join(domains) + ("\n" if domains else ""), encoding="utf-8")


if __name__ == "__main__":
    process_kind("blocklist")
    process_kind("allowlist")