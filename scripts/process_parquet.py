import pandas as pd

df = pd.read_parquet("data/processed/brfss_2025.parquet")
print(df.shape)
print(df.head())

