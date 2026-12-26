import shutil, datetime
from pathlib import Path

base_dir = Path(__file__).parent if "__file__" in globals() else Path.cwd()
folder = base_dir / "downloads_chaos"
for i in folder.iterdir():
    if i.is_file():
        form = i.suffix.lower()
        new_name = i.name
        if form in [".pdf", ".docx", ".txt", ".xlsx"]:
            target_dir = folder / "documents"
            if form == ".pdf":
                str_time = datetime.datetime.fromtimestamp(i.stat().st_ctime).strftime("%Y-%m-%d")
                new_name = f"{str_time}_{i.name}"
        elif form in [".jpg", ".jpeg", ".png", ".gif"]:
            target_dir = folder / "images"
        elif form in [".zip", ".rar", ".7z"]:
            target_dir = folder / "archive"
        else:
            target_dir = folder / "rest"
        target_dir.mkdir(exist_ok=True)
        shutil.move(i, target_dir / new_name)
