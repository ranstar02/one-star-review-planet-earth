#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth -- make.fun entry.

Writes a single one-line 1-star review of Planet Earth to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Standard library only. Deterministic: no network, no clock, no random.
"""

import os

MAX_LEN = 159

LINE = (
    "One star. Great planet, terrible onboarding: "
    "you're born crying, naked, and nobody explains the controls."
)


def main() -> None:
    if not 1 <= len(LINE) <= MAX_LEN:
        raise ValueError(
            f"review must be 1-{MAX_LEN} chars, got {len(LINE)}"
        )
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("review must be a single line")
    if not LINE.strip():
        raise ValueError("review must not be only whitespace")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the review")


if __name__ == "__main__":
    main()
