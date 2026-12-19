"""Write the last-cookie excuse to entry.txt."""

import os

LINE = (
    "It was shaped like a snowman and already melting under pressure—"
    "I just finished what December started."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
