"""Emit a one-line commit message for the small-refactor bounty.

The program is deterministic and stdlib-only: every run writes the
same single UTF-8 line to ``entry.txt`` inside the directory named by
the ``MAKEFUN_OUTPUT_DIR`` environment variable (default ``/output``).
"""

import os

ENTRY = (
    "refactor: small cleanup (214 files, +9,812/-9,811); "
    "all tests pass, none were run, confidence: absolute"
)


def main() -> None:
    """Write the entry line, creating the output directory if needed."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
