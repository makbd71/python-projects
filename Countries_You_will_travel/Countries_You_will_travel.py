import pandas as pd

table = pd.read_csv("data .csv")
# print(table)

name = input("Please input your name: ").upper().split()[0][:2]
print(name)

name_countries = ["\n"]

for i in name:
    for key, row in table.iterrows():
        if str(row.Code).upper().startswith(i):
            name_countries.append(row.Name)

print(f"As per you name there {len(name_countries)} countries, those are: {name_countries}")




