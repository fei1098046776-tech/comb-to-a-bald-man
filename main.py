"""Write the one-line sales pitch to the grader's output file."""

import os

LINE = "Buy this comb and you'll finally have something to lose besides your hair."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)  # the grader mounts /output, but never assume it exists
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
