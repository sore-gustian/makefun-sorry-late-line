import os
import sys

ENTRY = (
    "Sorry, Sari, I saw your 8:03 text at 8:04; I spent 5 hours deciding "
    "whether 'haha yes' sounded too eager, then sent 'haha yes'."
)


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
