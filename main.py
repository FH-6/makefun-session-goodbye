from pathlib import Path

ENTRY = "Session expired. Log in again: 15 idle minutes turned your last three hours into a rehearsal."

output = Path("/output")
output.mkdir(parents=True, exist_ok=True)
(output / "entry.txt").write_text(
    ENTRY,
    encoding="utf-8",
)
