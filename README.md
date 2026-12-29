# blocklist

A pipeline for generating a blocklist (ads, malware, etc.) from various sources.

## How it works

The pipeline consists of 7 steps (scripts 1 through 7) that are run by `0.blocklist.py`:

1. **download_source.py**: Downloads URLs listed in the source files (in `src/` directory) into the `raw/` directory.
2. **remove_IP.py**: Removes IP addresses from the downloaded files.
3. **remove_comment_and_description.py**: Strips comments and descriptions.
4. **adblock.py**: Extracts domains in adblock format.
5. **combine_files.py**: Combines all processed files into one.
6. **remove_single_host.py**: Removes single-word hosts (likely localhost, etc.).
7. **blocklist.py**: Create a single blocklist file.

## Source files

The source files are located in:
- `src/blocklist/` for blocklist sources
- `src/allowlist/` for allowlist sources

Each file in these directories contains URLs (one per line) to be downloaded.

## Usage

From the `script/` directory, run:

```bash
python3 0.blocklist.py
```

You can also run specific steps by using the `--start` and `--end` arguments.

For example, to run only steps 1 to 3:

```bash
python3 0.blocklist.py --start 1 --end 3
```

To list the steps:

```bash
python3 0.blocklist.py --list
```

## Output

The final blocklist will be generated in the `output/` directory (or check the script for the exact location).

## Notes

- The script `0.blocklist.py` is intended to be run from the `script/` directory.
- Ensure you have the required dependencies (requests) installed.
