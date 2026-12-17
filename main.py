import os

TEXT = "Rollback Failed Successfully (backup was decorative; confidence was production-grade)"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
