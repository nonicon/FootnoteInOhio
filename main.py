#!/usr/bin/env python3
"""Footnote in Ohio: a one-line excuse for a delayed game.

The entry program for the make.fun competition "One Line, One Excuse".
It writes a single funny sentence (at most 200 characters) excusing a
game studio for delaying its biggest game yet again, to entry.txt in
the output directory. Standard library only, no network access.
"""

import os
import sys

# The entry: one sentence, written in the voice of a studio statement
# that starts out professional and quietly falls apart. The excuse is
# specific (a fan wiki, 4,000 animations, one footnote, Ohio) and then
# pushed one absurd step further: the footnote no longer even exists,
# and the studio is rebuilding anyway. The punch lands on the final
# clause.
EXCUSE = (
    "Our biggest game slipped again because the fan wiki declared the "
    "hero left-handed, so we are rebuilding 4,000 animations to match "
    "a footnote by a teenager in Ohio, who has since deleted it."
)


def output_dir() -> str:
    """Return the directory the entry file belongs in.

    The grader sets OUTPUT_DIR; /output is the documented default.
    """
    return os.environ.get("OUTPUT_DIR") or "/output"


def main() -> int:
    out = output_dir()
    os.makedirs(out, exist_ok=True)

    # Clean only the contents of the output directory, never the
    # directory itself: under the grader it is a mount point, and
    # removing it would fail with EBUSY.
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)

    # The gate requires UTF-8 text of 1 to 200 characters that is not
    # only white space. Fail loudly here rather than ship a bad line.
    assert 1 <= len(EXCUSE) <= 200, len(EXCUSE)
    assert EXCUSE.strip()

    entry_path = os.path.join(out, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")

    print(f"wrote {entry_path} ({len(EXCUSE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
