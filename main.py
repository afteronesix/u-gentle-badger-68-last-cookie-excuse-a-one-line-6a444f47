"""Write the last-cookie excuse to entry.txt.

Voice choice: mock-heroic excuse — the snowman cookie was "already
melting under pressure", so eating it becomes finishing December's
work rather than stealing the last cookie. Shifting blame to the
season is the whole joke, kept to a single line.
"""

import os

LINE = (
    "It was shaped like a snowman and already melting under pressure—"
    "I just finished what December started."
)


def main():
    # Guard the one-line gate: non-empty, single line, within length.
    assert 0 < len(LINE) <= 200 and "\n" not in LINE, "entry must be one short line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
