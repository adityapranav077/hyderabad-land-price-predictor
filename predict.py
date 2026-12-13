
import pandas as pd
import joblib

# Load saved model
saved_data = joblib.load("models/land_price_model.pkl")

model = saved_data["model"]
feature_columns = saved_data["feature_columns"]

print("===== HYDERABAD LAND PRICE PREDICTOR =====")

# Get property details
locality = input("Enter locality: ")
area = float(input("Enter land area in square yards: "))
metro_distance = float(input("Distance to nearest metro (km): "))
road_width = float(input("Road width (feet): "))

# Create input data
input_data = pd.DataFrame(
    0, index=[0], columns=feature_columns
)

input_data["area_sq_yards"] = area
input_data["distance_to_metro_km"] = metro_distance
input_data["road_width_ft"] = road_width

locality_column = "locality_" + locality

if locality_column not in feature_columns:
    print("Sorry, locality not available in our dataset.")
else:
    input_data[locality_column] = 1

    # Predict price per square yard
    price_per_sq_yard = model.predict(input_data)[0]

    # Calculate total estimated price
    total_price = price_per_sq_yard * area

    print("\n===== PREDICTION RESULT =====")
    print(f"Estimated price per square yard: Rs. {price_per_sq_yard:,.2f}")
    print(f"Estimated total land price: Rs. {total_price:,.2f}")
