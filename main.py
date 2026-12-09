#!/usr/bin/env python3
"""Write one funny family-group-chat line to /output/entry.txt.

Entry for the make.fun bounty "One Line From the Family Group Chat at 3 A.M."
($2, https://make.fun/bounty/u-gemsen-one-line-from-the-family-group-chat-at-3-a-m-473fe453),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one funny line that could land
in a family group chat at 3 a.m., at most 180 characters, judged pairwise
on funniness first, then how instantly the family situation is recognized,
then surprise. The joke is the aunt answering a message from 2019 —
instantly recognizable, concrete, and the twist lands on the last words.
"""

import os
from pathlib import Path

LINE = (
    "Auntie just replied 'congratulations!' to a message from 2019 \u2014 "
    "the wedding happened, the divorce happened, and the baby starts "
    "school tomorrow."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
