"""A one-line resignation note written from the cat's point of view, no more than 200 characters or 25 words."""

import os

ENTRY = "Dear Human, I resign effective immediately: unpaid 6am yowling, litter-box conditions, and kibble delays are beneath me. — Your Cat"

assert 1 <= len(ENTRY) <= 200, len(ENTRY)
assert len(ENTRY.split()) <= 25, len(ENTRY.split())
assert "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")
