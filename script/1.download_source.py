#!/usr/bin/env python3
import re
from pathlib import Path
import requests

INVALID_CHARS = re.compile(r'[\\/*?:"<>|]')
TIMEOUT = 30


def url_to_filename(url: str) -> str:
    clean = re.sub(r"^https?://", "", url.strip())
    return INVALID_CHARS.sub("_", clean)


def download_group(kind: str):
    src_dir = Path(f"../src/{kind}")
    if not src_dir.exists():
        print(f"Skip: {src_dir} not found")
        return

    for list_file in sorted(src_dir.iterdir()):
        if not list_file.is_file() or list_file.name == "do_not_download":
            continue

        out_dir = Path(f"../raw/{kind}/{list_file.name}")
        out_dir.mkdir(parents=True, exist_ok=True)

        urls = [
            line.strip()
            for line in list_file.read_text(encoding="utf-8", errors="ignore").splitlines()
            if line.strip() and not line.strip().startswith("#")
        ]

        for url in urls:
            filename = url_to_filename(url)
            dest = out_dir / filename
            try:
                resp = requests.get(url, timeout=TIMEOUT)
                resp.raise_for_status()
                dest.write_bytes(resp.content)
                print(f"OK   [{kind}/{list_file.name}] {url}")
            except requests.RequestException as exc:
                print(f"FAIL [{kind}/{list_file.name}] {url} -> {exc}")


if __name__ == "__main__":
    download_group("allowlist")
    download_group("blocklist")