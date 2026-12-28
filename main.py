import os

LINE = "Sorry I'm late, I answered the cover-shift ad for my own job, and HR just sent me a calendar invite to interview myself at 9."

assert LINE.isascii()
assert 1 <= len(LINE) <= 155

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
