from flask import Flask, request, jsonify
import pandas as pd
import pickle
import warnings

# Suppress sklearn version warnings (optional but recommended)
warnings.filterwarnings("ignore", category=UserWarning)

app = Flask(__name__)

# -------------------------------
# Load model ONCE at startup
# -------------------------------
def load_model():
    with open("ckd_pipeline.pkl", "rb") as f:
        return pickle.load(f)

model = load_model()


@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "CKD Prediction API is running"})


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json(force=True)

        if not data:
            return jsonify({"error": "No input data provided"}), 400

        # Convert JSON to DataFrame
        input_df = pd.DataFrame([data])

        # Predictions
        prediction = int(model.predict(input_df)[0])
        probability = float(model.predict_proba(input_df)[0][1])

        return jsonify({
            "prediction": prediction,
            "ckd_probability": round(probability, 3)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    # Debug OFF to prevent reloader + threading issues
    app.run(host="0.0.0.0", port=5001, debug=False)
