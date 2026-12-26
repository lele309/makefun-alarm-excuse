import os

TEXT = "I did ring — in my head, at full volume, then I snoozed myself out of solidarity and woke up as a clock with a guilty conscience."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
