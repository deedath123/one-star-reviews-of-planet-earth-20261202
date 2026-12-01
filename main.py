"""One-Star Reviews of Planet Earth — make.fun entry.

Writes the locked one-line review to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt as fallback). Stdlib only, deterministic.

Verified 2026-12-02: entry 157 chars / 157 bytes, no trailing newline,
sha256 80caf0fe038eb5ca2b8d6d3792898fad670e530edaeeaf13cbbfd70777142b13,
byte-identical across repeated runs including clean env (env -i).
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
