
import requests

url = "http://127.0.0.1:5000/predict"

booking = {
    "hotel": "City Hotel",
    "lead_time": 30,
    "arrival_date_year": 2017,
    "arrival_date_month": "August",
    "arrival_date_week_number": 32,
    "arrival_date_day_of_month": 10,
    "stays_in_weekend_nights": 1,
    "stays_in_week_nights": 2,
    "adults": 2,
    "children": 0,
    "babies": 0,
    "meal": "BB",
    "country": "PRT",
    "market_segment": "Online TA",
    "distribution_channel": "TA/TO",
    "is_repeated_guest": 0,
    "previous_cancellations": 0,
    "previous_bookings_not_canceled": 0,
    "reserved_room_type": "A",
    "assigned_room_type": "A",
    "booking_changes": 0,
    "deposit_type": "No Deposit",
    "days_in_waiting_list": 0,
    "customer_type": "Transient",
    "adr": 100.0,
    "required_car_parking_spaces": 0,
    "total_of_special_requests": 1
}

response = requests.post(url, json=booking)

print("Status Code:", response.status_code)
print("Prediction:", response.json())
