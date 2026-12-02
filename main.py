#!/usr/bin/env python3
"""Late Line, Big Laugh -- one-line entry generator.

Writes the final entry line to entry.txt inside the output directory.
"""

import os

LINE = "My car was towed by a parade, so I marched in as the float."
MAX_LINE_LENGTH = 140
ENTRY_FILENAME = "entry.txt"


def get_line():
    """Return the final entry line."""
    return LINE


def validate_line(line):
    """Validate the entry line: 1-140 chars and not blank."""
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if not line.strip():
        raise ValueError("line must not be blank")
    if len(line) < 1 or len(line) > MAX_LINE_LENGTH:
        raise ValueError("line must be 1-140 characters long")
    return line


def _resolve_output_dir():
    """Resolve the output directory, falling back to ./output."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = "./output"
        os.makedirs(output_dir, exist_ok=True)
    return output_dir


def write_entry(line, output_dir=None):
    """Write the validated line plus a newline to entry.txt."""
    if output_dir is None:
        output_dir = _resolve_output_dir()
    else:
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return path


def main():
    """Generate and write the entry."""
    line = get_line()
    validate_line(line)
    write_entry(line)


if __name__ == "__main__":
    main()
