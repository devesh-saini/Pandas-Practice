import pandas as pd 
# import numpy as np 

df = pd.read_csv("./netflix1.csv")
pd.set_option("display.max_columns", None)

ratings = df[["rating"]]
df.drop(columns="rating", inplace=True)

df.drop_duplicates(inplace=True)
#print(df.info())

df["show_id"] = df["show_id"].apply(lambda id: id.split("s")[1])

newColNames = []

for col in df.columns:
    newColNames.append(col.capitalize())

newColNames[0] = "ID"
newColNames[5] = "Release_date"
newColNames[-1] = "Category"

df.columns = newColNames

df["ID"] = df["ID"].astype(int)

df["Release_date"] = df["Release_date"].apply(lambda date: date.replace("/", "-"))

df.to_csv("CleanNetflix1.csv", index=False)
