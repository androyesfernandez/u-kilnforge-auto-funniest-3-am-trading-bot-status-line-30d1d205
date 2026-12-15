#!/usr/bin/env python3
"""Funniest 3 AM Trading Bot Status Line entry.

Writes one 111-character status line to entry.txt in the output
directory, with no trailing newline, so the file content is exactly
the judged line. The output directory defaults to /output and can be
overridden with the OUTPUT_DIR environment variable for local testing.
"""

import os


STATUS_LINE = (
    "03:47 — BTC -6.2%, still long. I didn't panic-sell. "
    "I panic-held professionally for four hours. Say we're okay."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(STATUS_LINE)


if __name__ == "__main__":
    main()
