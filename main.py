"""Late Line, Big Laugh - one-line entry.

Writes a single funny reason for being late to work to entry.txt.
Deterministic: the same bytes on every run. No network, no external
input files, no randomness.
"""

import os

LINE = "My car was towed by a parade, so I marched in as the float."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
