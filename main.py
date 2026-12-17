"""Cat's Out-of-Office: write the cat's one-line auto-reply.

The grader runs this program and judges the single line it writes
to /output/entry.txt (UTF-8, 1 to 200 characters) against the
other entries two at a time.
"""

import os

LINE = (
    "Out of office: my human is on vacation, so I'm acting manager "
    "now. My first decision is a nap, effective immediately; all "
    "follow-ups will be ignored from the sunbeam."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local run without a writable /output: show the line instead.
        print(LINE)


if __name__ == "__main__":
    main()
