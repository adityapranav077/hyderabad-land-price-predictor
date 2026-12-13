import pandas as pd
import joblib

from sklearn.linear_model import LinearRegression

# Load dataset
data = pd.read_csv("data/land_prices.csv")

# Convert locality into numerical features
data = pd.get_dummies(data, columns=["locality"], dtype=int)

# Separate input features and target
X = data.drop("price_per_sq_yard_inr", axis=1)
y = data["price_per_sq_yard_inr"]

# Train model using the complete dataset
model = LinearRegression()
model.fit(X, y)

# Save model and feature information together
joblib.dump(
    {
        "model": model,
        "feature_columns": X.columns.tolist()
    },
    "models/land_price_model.pkl"
)

print("Model saved successfully!")