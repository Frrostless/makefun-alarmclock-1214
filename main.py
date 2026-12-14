import os

# Alarm clock excuse entry, version 4 (champion): one line, 200 characters or fewer.
ENTRY = "\"At 6:30 you opened one eye and said 'prove it'; I am a clock, not a lawyer.\""

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
