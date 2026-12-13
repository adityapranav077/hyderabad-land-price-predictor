import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv("data/land_prices.csv")

# Graph 1: Average land price by locality
average_prices = data.groupby("locality")[
    "price_per_sq_yard_inr"
].mean()

print("Average Land Prices:")
print(average_prices)

plt.figure(figsize=(9, 5))
average_prices.plot(kind="bar")

plt.title("Average Land Price by Locality")
plt.xlabel("Locality")
plt.ylabel("Price per Square Yard (INR)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("average_prices.png")
plt.show()
plt.close()

# Graph 2: Metro distance versus land price
plt.figure(figsize=(9, 5))

sns.scatterplot(
    data=data,
    x="distance_to_metro_km",
    y="price_per_sq_yard_inr",
    hue="locality"
)

plt.title("Metro Distance vs Land Price")
plt.xlabel("Distance to Metro (KM)")
plt.ylabel("Price per Square Yard (INR)")
plt.tight_layout()

plt.savefig("metro_distance.png")
plt.show()
plt.close()

print("\nBoth graphs have been saved successfully!")