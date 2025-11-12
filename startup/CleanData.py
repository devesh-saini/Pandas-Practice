import pandas as pd
from pandas.core.frame import DatetimeArray 

dataInit = pd.read_csv("./startup_funding.csv")
data = dataInit

pd.set_option("display.max_columns", None)
#pd.set_option("display.max_rows", None)

newColNames = ["Sr", "Date", "Startup_Name", "Industry", "Sub_Industry", "Location", "Investors_Name", "Investment_Type", "Amount_USD", "Remarks"]
data.columns = newColNames

Remarks = data["Remarks"]
data.drop(columns="Remarks", inplace=True)
data.drop_duplicates(inplace = True)
data = data.dropna()

print(data.info())

data.to_csv("CleanedStartupData.csv", index=False)
