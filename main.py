import pandas as pd

data = pd.read_csv("data/train.csv")

print("First 5 rows:")
print(data.head())

print("\nDataset shape:")
print(data.shape)