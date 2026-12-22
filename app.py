
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

days = [1, 2, 3, 4, 5, 6, 7]
energy = [5.2, 6.1, 5.8, 7.0, 6.5, 7.4, 6.8]

def predict_energy():
    n = len(days)
    mean_x = sum(days) / n
    mean_y = sum(energy) / n

    numerator = sum(
        (days[i] - mean_x) * (energy[i] - mean_y)
        for i in range(n)
    )
    denominator = sum(
        (x - mean_x) ** 2 for x in days
    )

    slope = numerator / denominator
    intercept = mean_y - slope * mean_x

    return max(0, intercept + slope * 8)

@app.route("/")
def home():
    return "PowerWise AI Backend is running!"

@app.route("/predict", methods=["GET"])
def predict():
    prediction = predict_energy()

    return jsonify({
        "project": "PowerWise AI",
        "model": "Linear Regression",
        "predicted_energy": round(prediction, 2),
        "unit": "kWh",
        "training_samples": 7
    })

if __name__ == "__main__":
    app.run()
  
