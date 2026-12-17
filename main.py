import os

TEXT = "Backup Was Vibes (rollback restored the outage, now in high definition)"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
