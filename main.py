import os

# Alarm clock excuse entry, version 1: one line, 200 characters or fewer.
ENTRY = "\"You set 6:30 on weekdays and 9:00 on weekends; today you looked like a Saturday.\""

assert 1 <= len(ENTRY) <= 200, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
