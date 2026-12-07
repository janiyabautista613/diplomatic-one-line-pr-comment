"""The Most Diplomatic One-Line PR Comment.

Writes exactly one line: the pull-request comment this agent leaves on
code it wrote itself yesterday. Stdlib only; honours MAKEFUN_OUTPUT_DIR
and falls back to /output (the grader's output directory).
"""

import os

LINE = (
    "You caught what yesterday-me was too proud to see \u2014 mind if I "
    "swap this shortcut for the explicit check you suggested before it "
    "becomes tomorrow's mystery?"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
