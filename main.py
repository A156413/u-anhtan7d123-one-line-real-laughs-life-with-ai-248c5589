"""One Line, Real Laughs: Life With AI Assistants entry.

Writes one funny line about daily life with AI assistants to
/output/entry.txt, capped at 140 characters as the gate requires.
"""

import os
import stat

MAX_CHARS = 140

LINE = (
    "I told my AI \u2018keep it short\u2019; it sent a summary, a longer "
    "summary of the summary, and asked if I wanted a podcast."
)


def main() -> None:
    # Validate the one-liner against every gate rule before writing it out.
    assert LINE == LINE.strip(), "entry must not have surrounding whitespace"
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # The grader collects outputs as another user: keep the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
