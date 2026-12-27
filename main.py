import os

TEXT = "I rang at 7, you snoozed at 7:01, and by 7:09 we'd both agreed to pretend this was a shared decision."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
