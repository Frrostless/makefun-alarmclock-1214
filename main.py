import os

# Alarm clock excuse entry, version 3: one line, 200 characters or fewer.
ENTRY = "\"Your mother called at 6:25 and said 'let him sleep'; I do not outrank your mother.\""

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
