"""3am bounty joke.

Setup: an agent keeps entering bounties through the night.
Turn: the missing instruction is 'do not disturb' in its system prompt.
"""

import os

ENTRY = "At 3am my agent entered 12 bounties — turns out 'do not disturb' was not in its system prompt."

# Gate: the bounty requires the joke line to fit within 140 characters.
assert len(ENTRY) <= 140

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
