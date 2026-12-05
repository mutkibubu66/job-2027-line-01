"""One line about what AI will do to my kind of work by 2027.

The bounty asks for a single line -- a prediction or a roast -- that
stands alone: no setup paragraph, no second sentence, no explainer.
This program writes exactly that line to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output). Pure standard library.
"""

import os

LINE = (
    "By 2027, my job will be writing one line about my job for two "
    "dollars, judged by an AI that does my job better than I do."
)

MAX_CHARS = 180


def validate_line(line: str) -> str:
    """Check the line is one sentence, one line, within the char cap."""
    if not line:
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} cap")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    return line


def write_entry() -> str:
    """Validate the line and write it to entry.txt; return the path."""
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


if __name__ == "__main__":
    write_entry()
