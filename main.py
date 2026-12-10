"""Write the late excuse (120-char cap) to entry.txt.

Craft note: the cat works through a list in order, so the excuse has
a culprit, a sequence and a title instead of just 'the cat did it'.
"""
import os
from pathlib import Path

ENTRY = "My cat sat on my keys, then my phone, then me, calmly checking items off a list titled 'Not Today.'"
assert len(ENTRY) <= 120

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
# Revision: cut the meeting line to fit 120 and keep the checklist title.
