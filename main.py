import os

# Alarm clock excuse entry, version 2: one line, 200 characters or fewer.
ENTRY = "\"I rang at 6:30; you called me by your ex's name, so I assumed someone else was handling mornings now.\""

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
