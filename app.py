"""
Flask API for Spam Classification

Author: Damodar Sadavarte
Role: Software Developer | Data Analyst | AI & ML Engineer
Email: damodarsadavarte2000@gmail.com
"""

from flask import Flask, request, jsonify
import pickle

# Initialize Flask app
app = Flask(__name__)

# Load trained model
with open("models/model.pkl", "rb") as f:
    model = pickle.load(f)

with open("models/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

# Home route (health check)
@app.route("/")
def home():
    return "<h2>ML Spam Classifier API Running</h2>"

# Prediction route
@app.route("/predict", methods=["POST"])
def predict():
    """
    Accepts JSON input:
    {
        "msg": "text here"
    }

    Returns:
    {
        "prediction": "spam / ham"
    }
    """

    data = request.get_json()

    # Validation
    if not data or "msg" not in data:
        return jsonify({"error": "msg key missing"}), 400

    msg = data["msg"]

    # Convert text to vector
    vector = vectorizer.transform([msg])

    # Predict
    prediction = model.predict(vector)[0]

    return jsonify({
        "input_message": msg,
        "prediction": prediction
    })

# Run server
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
