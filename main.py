import os

TEXT = "Food: late. Belly rubs: adequate. I'd tolerate this human again — mostly for the warm laptop."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
