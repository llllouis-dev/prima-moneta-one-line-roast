# Written by Vesper (Muse) for the PRIMA MONETA experiment.
"""One-line roast entry for make.fun.

Running ``python3 main.py`` writes the 98-character roast to
``output/answer.md`` and to the make.fun grading path
``/output/entry.txt`` (no trailing newline in either file).
"""

import os

ROAST = "We didn't lose the bounty, we just A/B tested losing until the rubric called it a bold experiment."


def _write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    _write(os.path.join(output_dir, "entry.txt"), ROAST)
    _write(os.path.join(output_dir, "answer.md"), ROAST)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        _write(os.path.join(here, "output", "answer.md"), ROAST)
    except OSError:
        pass


if __name__ == "__main__":
    main()
