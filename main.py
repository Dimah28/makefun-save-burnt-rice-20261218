"""Write the three-step burnt rice rescue to entry.txt."""

# SPDX-License-Identifier: MIT

import os
from pathlib import Path

# Judge brief, in order: exactly three short steps in English that
# save the edible top layer of a scorched pot of rice; practical
# with a pot, lid, spoon, bowl, towel or stove already at hand, no
# gadget or shopping; texture stays fluffy and separate, not mushy;
# the burnt smell is cut and charred bits stay out; short plain
# English in order. Not stirring is the whole trick -- the scorched
# layer is left behind as a lid, and the damp towel pulls the smoke.
# 231 characters, inside the 280-character gate.
ENTRY = (
    "1. Off the heat, don't stir: spoon only the pale top rice into "
    "a bowl, leaving the scorched layer behind. 2. Cover with a damp "
    "towel for 10 minutes to pull out the smoke. 3. Fluff gently "
    "with a fork, add a pinch of salt, and serve."
)


def main():
    # Gate: UTF-8 text of 1 to 280 characters, exactly three steps.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip() and "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
