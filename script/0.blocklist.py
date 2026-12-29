#!/usr/bin/env python3
"""Run the blocklist build pipeline from scripts 1 through 6.

This wrapper executes the following scripts in order:
  1.download_source.py
  2.remove_IP.py
  3.remove_comment_and_description.py
  4.adblock.py
  5.combine_files.py
  6.remove_single_host.py
  7.blocklist.py

The script is intended to be run from the blocklist/script directory.
"""

import argparse
import subprocess
import sys
from pathlib import Path

STEPS = [
    "1.download_source.py",
    "2.remove_IP.py",
    "3.remove_comment_and_description.py",
    "4.adblock.py",
    "5.combine_files.py",
    "6.remove_single_host.py",
    "7.blocklist.py",
]


def main():
    parser = argparse.ArgumentParser(description="Run blocklist build pipeline.")
    parser.add_argument("--start", type=int, default=1, help="Start step (1-7)")
    parser.add_argument("--end", type=int, default=len(STEPS), help="End step (1-7)")
    parser.add_argument("--list", action="store_true", help="List pipeline steps")
    args = parser.parse_args()

    if args.list:
        for i, step in enumerate(STEPS, 1):
            print(f"{i}. {step}")
        return

    script_dir = Path(__file__).resolve().parent
    for i in range(max(1, args.start), min(len(STEPS), args.end) + 1):
        script_path = script_dir / STEPS[i - 1]
        print(f"[{i}/{len(STEPS)}] Running {script_path.name}...")
        result = subprocess.run([sys.executable, str(script_path)], cwd=script_dir)
        if result.returncode != 0:
            print(f"Step {i} ({script_path.name}) failed with exit code {result.returncode}.")
            sys.exit(result.returncode)


if __name__ == "__main__":
    main()