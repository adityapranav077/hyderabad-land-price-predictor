
import pandas as pd
import pickle

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Load dataset
data = pd.read_csv("data/land_prices.csv")

# Convert locality into numerical columns
data = pd.get_dummies(
    data,
    columns=["locality"],
    dtype=int
)

# Separate features and target
X = data.drop("price_per_sq_yard_inr", axis=1)
y = data["price_per_sq_yard_inr"]

# Train and test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Evaluation
print("Actual prices:", list(y_test))
print("Predicted prices:", predictions)
print("Mean Absolute Error:",
      mean_absolute_error(y_test, predictions))
print("R2 Score:", r2_score(y_test, predictions))

# Save trained model and feature columns
with open("land_price_model.pkl", "wb") as file:
    pickle.dump({
        "model": model,
        "columns": X.columns.tolist()
    }, file)

print("\nModel saved successfully!")
