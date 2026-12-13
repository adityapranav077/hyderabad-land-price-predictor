from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd

# Create Flask application
app = Flask(__name__)

# Allow requests from the website
CORS(app)

# Load trained machine learning model
saved_data = joblib.load("models/land_price_model.pkl")

model = saved_data["model"]
feature_columns = saved_data["feature_columns"]


# Home route
@app.route("/")
def home():
    return "Hyderabad Land Price Predictor API is running!"


# Prediction route
@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json()

        # Get user inputs
        locality = data["locality"].strip()
        area = float(data["area"])
        metro_distance = float(data["metro_distance"])
        road_width = float(data["road_width"])

        # Validate inputs
        if area <= 0 or metro_distance < 0 or road_width <= 0:
            return jsonify({
                "error": "Please enter valid positive land details."
            }), 400

        # Create input dictionary
        input_data = {
            column: 0 for column in feature_columns
        }

        # Add numerical features
        input_data["area_sq_yards"] = area
        input_data["distance_to_metro_km"] = metro_distance
        input_data["road_width_ft"] = road_width

        # Add locality
        locality_column = "locality_" + locality

        if locality_column not in input_data:
            return jsonify({
                "error": "Locality not found. Use Gachibowli, Miyapur, Kukatpally, Kondapur, LB Nagar, or Uppal."
            }), 400

        input_data[locality_column] = 1

        # Convert input into DataFrame
        input_df = pd.DataFrame(
            [input_data],
            columns=feature_columns
        )

        # Make prediction
        predicted_price = model.predict(input_df)[0]

        total_price = predicted_price * area

        return jsonify({
            "predicted_price_per_sq_yard": round(float(predicted_price), 2),
            "total_price": round(float(total_price), 2)
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 400


# Start server
if __name__ == "__main__":
    app.run(debug=True, port=5000)
