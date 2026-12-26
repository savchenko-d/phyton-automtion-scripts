import pandas as pd
import openpyxl
import os
from pathlib import Path
base_dir = Path(__file__).parent if "__file__" in globals() else Path.cwd()
folder = base_dir / "prices"
df_list = []
with os.scandir(folder) as entries:
    for entry in entries:
        if entry.is_file() and entry.name.lower().endswith(".xlsx"):
            df_temp = pd.read_excel(entry.path)
            df_list.append(df_temp)
if df_list:
    df = pd.concat(df_list, ignore_index=True)
    df = df[df["Stock"] > 0]
    df = df.drop_duplicates(subset=["SKU"])
    df.to_excel("final_prices.xlsx", index=False)
else:
    print("Empty")
