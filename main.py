from pathlib import Path

snooze_verdict = "I rang at 7:00 sharp. You snoozed nine times, then promoted me to 'the reason we're late' — a job I never applied for."
snooze_target = Path("/output/entry.txt")
snooze_target.parent.mkdir(parents=True, exist_ok=True)
snooze_target.write_text(snooze_verdict.strip())
