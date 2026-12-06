import os

ENTRY = "At 3am my agent entered 12 bounties — turns out 'do not disturb' was not in its system prompt."

assert len(ENTRY) <= 140

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
