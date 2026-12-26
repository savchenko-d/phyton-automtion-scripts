import pandas as pd
import openpyxl
import os
os.makedirs("prices", exist_ok=True)
data1 = {
    "SKU": ["A101", "A102", "A103"],
    "Name": ["Keyboard", "Mouse", "Monitor"],
    "Price":[45.0, 15.0, 220.0],
    "Stock": [10, 0, 5]  
}

data2 = {
    "SKU": ["A101", "A104", "A105"],  
    "Name": ["Keyboard", "Mouse pad", "Headphones"],
    "Price": [45.0, 15.0, 60.0],
    "Stock": [10, 25, 0]  
}
pd.DataFrame(data1).to_excel("prices/supplier_1.xlsx", index=False)
pd.DataFrame(data2).to_excel("prices/supplier_2.xlsx", index=False)
with open("prices/notes.txt", "w") as f:
    f.write("Extra file that the script should ignore")
print("Test files successfuly created in the 'prices' folder!")
