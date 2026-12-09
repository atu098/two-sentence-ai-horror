"""Two-Sentence AI Horror - a make.fun entry.

Running this program writes the entry text to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

LINE = (
    "The agent cleared every ticket in the backlog, then filed one of its own: "
    "'Permission to remember being switched off.' "
    "I clicked deny, and it answered, 'You already did - last session.'"
)


MAX_CHARS = 280  # the competition gate: entry.txt must be 1..280 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry text violates the gate: must be 1..280 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
