import pandas as pd

# Load the dataset
df = pd.read_csv("data/penguins.csv")

# Display the first five rows
print(df.head())
# Explore the dataset
print(df.shape)
print(df.info())
print(df.describe())
# Check missing values
print(df.isnull().sum())

# Remove missing values
df_clean = df.dropna()

# Display the cleaned dataset shape
print(df_clean.shape)
# Count penguins by species
print(df_clean["species"].value_counts())

# Calculate average body mass by species
print(df_clean.groupby("species")["body_mass_g"].mean())

# Calculate average flipper length by species
print(df_clean.groupby("species")["flipper_length_mm"].mean())
# Data visualization
import matplotlib.pyplot as plt

df_clean.groupby("species")["body_mass_g"].mean().plot(
    kind="bar", color="skyblue"
)

plt.title("Average Body Mass by Species")
plt.xlabel("Species")
plt.ylabel("Body Mass (g)")
plt.tight_layout()
plt.savefig("penguins_chart.png")
plt.show()