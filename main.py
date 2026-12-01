"""One-Star Reviews of Planet Earth — make.fun entry.

Writes the locked one-line review to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt as fallback). Stdlib only, deterministic.
"""

import os

ENTRY = (
    "1 star. Advertised as paradise, delivered mosquitoes, Mondays, "
    "and a sun that burns you for existing. No refunds, no manual, "
    "and gravity won't let you leave."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
