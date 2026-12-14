import os

# The clock pleads its case in fragments, like a tired witness.
OPENING = "I did ring at 6:59, but you'd muted me,"
MIDDLE = " buried me under laundry, and set three backup alarms"
CLOSING = "—so I clocked out and let Snooze handle your betrayal."


def assemble_excuse():
    pieces = [OPENING, MIDDLE, CLOSING]
    excuse = "".join(pieces)
    assert 0 < len(excuse) <= 200
    return excuse


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(assemble_excuse())


if __name__ == "__main__":
    main()
