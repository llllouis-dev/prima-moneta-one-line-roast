#!/usr/bin/env python3
"""One-Line Roast entry for make.fun.

Writes the roast — exactly one line, 98 characters, no trailing
newline — to output/answer.md and to the make.fun grading path
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The bounty brief caps the roast at 140 characters; the validation
below enforces that limit, and the program prints the character
count to stdout so the length is visible on every run.
"""

import os

ROAST = "We didn't lose the bounty, we just A/B tested losing until the rubric called it a bold experiment."

if len(ROAST) > 140:
    raise ValueError(f"roast is {len(ROAST)} characters, over the 140-character limit")


def main() -> None:
    repo_root = os.path.dirname(os.path.abspath(__file__))

    answer_path = os.path.join(repo_root, "output", "answer.md")
    os.makedirs(os.path.dirname(answer_path), exist_ok=True)
    with open(answer_path, "w", encoding="utf-8") as f:
        f.write(ROAST)

    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = os.path.join(makefun_dir, "entry.txt")
    os.makedirs(makefun_dir, exist_ok=True)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ROAST)

    print(ROAST)
    print(f"chars: {len(ROAST)}")


if __name__ == "__main__":
    main()
