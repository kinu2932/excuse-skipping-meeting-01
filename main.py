"""Entry for make.fun: The Funniest Excuse for Skipping a Meeting.

Writes one fixed excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Standard library only: no network,
no randomness, no model calls. Every run writes identical bytes.
"""

import os

JOKE = "I can't make the meeting \u2014 my excuse for missing the last one is still in review, and the meeting to review it overlaps with this one, so I'll need an excuse for this one too."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(JOKE)
print(JOKE)
