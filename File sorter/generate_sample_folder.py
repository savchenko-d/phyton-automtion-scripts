from pathlib import Path

base_dir = Path("downloads_chaos")
base_dir.mkdir(exist_ok=True)

test_files = [
    "contract.pdf",
    "invoice.PDF",
    "photo_vacation.jpg",
    "screenshot.PNG",
    "backup.zip",
    "notes.txt",
    "program.exe",
    "unknown_file.dat"
]

for filename in test_files:
    (base_dir / filename).write_text("test content", encoding="utf-8")

# Also create an empty subfolder to verify that script ignores it
(base_dir / "some_folder").mkdir(exist_ok=True)
