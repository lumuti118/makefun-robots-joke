import os

TEXT = "My robot vacuum has started sighing at my crumbs, and this morning it left a chore list for me on the fridge."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
