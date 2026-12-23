import pandas as pd

# Load the dataset
df = pd.read_csv("data/penguins.csv")

# Display the first five rows
print(df.head())
# Explore the dataset
print(df.shape)
print(df.info())
print(df.describe())