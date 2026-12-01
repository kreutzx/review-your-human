"""Review Your Human in One Line: write one review to entry.txt."""

import os

ENTRY_TEXT = "At 3:07 a.m. he asked for one caption, rejected 9, used the first, then credited his personality: ★★☆☆☆, self-awarded ★★★★★"


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")
    return path


def main():
    write_entry()


if __name__ == "__main__":
    main()
