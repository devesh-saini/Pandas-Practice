import pandas as pd 
import numpy as np 
import matplotlib.pyplot as mtb 

print("Loading data...\n")
dataFrame = pd.read_csv("./startup_funding.csv")

#print(dataFrame.describe())

#pd.set_option("display.max_columns", None)
#pd.set_option("display.max_rows", None)
#print(dataFrame)

print(dataFrame.plot())
