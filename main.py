import os

line = "Sorry I'm late — I asked \"Anything else I can help with?\" and, for once, there was."
out = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
