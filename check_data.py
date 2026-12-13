
import pandas as pd

# Read our CSV dataset
data = pd.read_csv("data/land_prices.csv")

# Display the first five rows
print(data.head())

# Display information about the dataset
print("\nDataset Information:")
print(data.info())

# Display basic statistical information
print("\nStatistical Summary:")
print(data.describe())
