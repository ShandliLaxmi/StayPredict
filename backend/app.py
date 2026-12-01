
from flask import Flask, request, jsonify
from flask_cors import CORS

import joblib
import pandas as pd
import os

# Initialize Flask
app = Flask(__name__)
CORS(app)

# Locate backend folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load saved ML files
model = joblib.load(os.path.join(BASE_DIR, "model.pkl"))
threshold = joblib.load(os.path.join(BASE_DIR, "threshold.pkl"))
features = joblib.load(os.path.join(BASE_DIR, "features.pkl"))


# Home route
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to StayPredict API!",
        "status": "Backend is running"
    })


# Prediction route
@app.route("/predict", methods=["POST"])
def predict():

    try:
        # Receive booking details
       data = request.get_json(silent=True)

        if not isinstance(data, dict):
        return jsonify({
            "error": "Please send a valid JSON object"
        }), 400
        import math

        numeric_features = [
        "lead_time",
        "arrival_date_year",
        "arrival_date_week_number",
        "arrival_date_day_of_month",
        "stays_in_weekend_nights",
        "stays_in_week_nights",
        "adults",
        "children",
        "babies",
        "is_repeated_guest",
        "previous_cancellations",
        "previous_bookings_not_canceled",
        "booking_changes",
        "days_in_waiting_list",
        "adr",
        "required_car_parking_spaces",
        "total_of_special_requests"
        ]

        for feature in numeric_features:
            if feature in data:
                try:
                    value = float(data[feature])

                    if not math.isfinite(value):
                        raise ValueError()

                    data[feature] = value

                except (ValueError, TypeError):
                    return jsonify({
                        "error": f"{feature} must contain a valid number"
                    }), 400

        # Calculate derived features
        if "stays_in_weekend_nights" in data and "stays_in_week_nights" in data:
            data["total_nights"] = (
                data["stays_in_weekend_nights"]
                + data["stays_in_week_nights"]
            )

        if all(key in data for key in ["adults", "children", "babies"]):
            data["total_guests"] = (
                data["adults"] + data["children"] + data["babies"]
            )

        # Check for missing features
        missing = [feature for feature in features if feature not in data]

        if missing:
            return jsonify({
                "error": "Missing booking information",
                "missing_features": missing
            }), 400

        # Arrange data in the exact training feature order
        input_data = pd.DataFrame(
            [[data[feature] for feature in features]],
            columns=features
        )

        # Get cancellation probability (class 1)
        probabilities = model.predict_proba(input_data)[0]

        classes = list(model.classes_)
        cancellation_index = classes.index(1)

        cancellation_probability = float(
            probabilities[cancellation_index]
        )

        # Apply saved classification threshold
        prediction = int(cancellation_probability >= threshold)

        result = (
            "Likely to be Cancelled"
            if prediction == 1
            else "Likely to be Not Cancelled"
        )

        # Return prediction
        return jsonify({
            "prediction": prediction,
            "result": result,
            "cancellation_probability": round(
                cancellation_probability * 100, 2
            ),
            "threshold": float(threshold)
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# Run application
if __name__ == "__main__":
    app.run(debug=True)
