"""Forgot Your Password Again: The One-Line Excuse.

Writes one excuse (<= 140 characters) with one believable personal
detail to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

LINE = (
    "Sorry — it's my ex's birthday backwards, and I spent three years "
    "successfully forgetting her birthday."
)


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "line must be exactly one line"
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
