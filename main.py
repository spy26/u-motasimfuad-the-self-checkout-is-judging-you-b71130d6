"""Self-checkout one-liner entry.

Writes the chosen judging-machine line to a file inside the output
directory handed over by the harness. The program never touches the
repository itself and never removes anything.
"""

import os
import sys

ENTRY = (
    "Twelve yoghurts. That's not shopping, that's a personality trait. "
    "Please collect your judgment below."
)

MAX_CHARS = 200
OUTPUT_FILENAME = "entry.txt"


def _entry_ok(line):
    """Small sanity pass on the line before it is written out."""
    if not line:
        return False, "entry is empty"
    if not line.strip():
        return False, "entry is only whitespace"
    if line != line.strip():
        return False, "entry has leading or trailing whitespace"
    if "\n" in line or "\r" in line:
        return False, "entry spans more than one line"
    if len(line) > MAX_CHARS:
        return False, "entry is %d chars, over the %d limit" % (
            len(line),
            MAX_CHARS,
        )
    return True, ""


def _output_dir():
    """Harness directory when provided, otherwise the default."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return "/output"


def main():
    ok, why = _entry_ok(ENTRY)
    if not ok:
        print("invalid entry: %s" % why, file=sys.stderr)
        return 1

    target_dir = _output_dir()
    os.makedirs(target_dir, exist_ok=True)

    target = os.path.join(target_dir, OUTPUT_FILENAME)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    print("wrote %d chars to %s" % (len(ENTRY), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
