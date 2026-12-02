"""Write a one-line excuse for being late to work.

This program writes a single witty line to /output/entry.txt,
the funniest excuse for being late to work, for make.fun's
"Late Line, Big Laugh" bounty. The entry is written as UTF-8
text with no trailing newline.
"""

import os

ENTRY = "Traffic was fine \u2014 my bed held a performance review and decided I needed a raise in sleep."
# The entry is a single line: no trailing newline is written.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
