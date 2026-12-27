from pathlib import Path

LINE = "I rang at 7, you snoozed at 7:01, and by 7:09 we'd both agreed to pretend this was a shared decision."

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")
