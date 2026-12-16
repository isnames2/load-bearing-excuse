import os

EXCUSE = "My weekend patch was only meant to last two days; it now routes every payment, and pulling it kills checkout — so it gets a monitor, a name, and my respect."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(EXCUSE + "\n")
