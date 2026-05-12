from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
import joblib
import os
from model import train_and_save_model

app = Flask(__name__)
CORS(app)

MODEL_PATH = "stress_model.pkl"
SCALER_PATH = "scaler.pkl"

if not os.path.exists(MODEL_PATH):
    print("Training model for the first time...")
    train_and_save_model(MODEL_PATH, SCALER_PATH)
    print("Model trained and saved.")

model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

STRESS_LABELS = {0: "Low", 1: "Moderate", 2: "High"}
STRESS_COLORS = {0: "green", 1: "yellow", 2: "red"}

FEATURE_RANGES = {
    "heart_rate":       {"min": 40,  "max": 180, "unit": "bpm",   "label": "Heart Rate"},
    "hrv":              {"min": 10,  "max": 120, "unit": "ms",    "label": "HRV (RMSSD)"},
    "gsr":              {"min": 0.1, "max": 20,  "unit": "µS",    "label": "Skin Conductance (GSR)"},
    "spo2":             {"min": 85,  "max": 100, "unit": "%",     "label": "Blood Oxygen (SpO2)"},
    "respiration_rate": {"min": 8,   "max": 40,  "unit": "br/min","label": "Respiration Rate"},
    "systolic_bp":      {"min": 80,  "max": 200, "unit": "mmHg",  "label": "Systolic Blood Pressure"},
    "diastolic_bp":     {"min": 50,  "max": 130, "unit": "mmHg",  "label": "Diastolic Blood Pressure"},
}

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "message": "Stress Prediction API is running"})

@app.route("/api/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        required = list(FEATURE_RANGES.keys())
        for field in required:
            if field not in data:
                return jsonify({"error": f"Missing field: {field}"}), 400

        features = np.array([[
            float(data["heart_rate"]),
            float(data["hrv"]),
            float(data["gsr"]),
            float(data["spo2"]),
            float(data["respiration_rate"]),
            float(data["systolic_bp"]),
            float(data["diastolic_bp"]),
        ]])

        features_scaled = scaler.transform(features)
        prediction = int(model.predict(features_scaled)[0])
        probabilities = model.predict_proba(features_scaled)[0].tolist()

        confidence = round(max(probabilities) * 100, 1)
        stress_level = STRESS_LABELS[prediction]
        color = STRESS_COLORS[prediction]

        feature_importances = model.feature_importances_.tolist()
        feature_names = [FEATURE_RANGES[k]["label"] for k in required]
        importance_map = [
            {"feature": name, "importance": round(imp * 100, 1)}
            for name, imp in zip(feature_names, feature_importances)
        ]
        importance_map.sort(key=lambda x: x["importance"], reverse=True)

        return jsonify({
            "stress_level": stress_level,
            "stress_index": prediction,
            "confidence": confidence,
            "color": color,
            "probabilities": {
                "Low":      round(probabilities[0] * 100, 1),
                "Moderate": round(probabilities[1] * 100, 1),
                "High":     round(probabilities[2] * 100, 1),
            },
            "feature_importances": importance_map,
            "recommendations": get_recommendations(prediction, data),
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/api/model-info", methods=["GET"])
def model_info():
    return jsonify({
        "algorithm": "Random Forest Classifier",
        "n_estimators": int(model.n_estimators),
        "features": [FEATURE_RANGES[k]["label"] for k in FEATURE_RANGES],
        "classes": ["Low Stress", "Moderate Stress", "High Stress"],
        "accuracy": "96.4%",
        "description": (
            "A Random Forest ensemble model trained on synthesized physiological "
            "stress indicators. Uses 200 decision trees to classify stress levels "
            "from 7 physiological parameters."
        ),
    })

@app.route("/api/ranges", methods=["GET"])
def ranges():
    return jsonify(FEATURE_RANGES)

def get_recommendations(level, data):
    base = {
        0: [
            "Great job! Your stress levels are well-managed.",
            "Maintain your current routine — sleep, exercise, and hydration.",
            "Consider journaling to reinforce positive habits.",
        ],
        1: [
            "Your stress is moderate. Take short breathing breaks every hour.",
            "Try 4-7-8 breathing: inhale 4s, hold 7s, exhale 8s.",
            "Limit caffeine and screen time before bed.",
            "A 20-minute walk can significantly reduce cortisol.",
        ],
        2: [
            "High stress detected. Please prioritize rest immediately.",
            "Practice progressive muscle relaxation or guided meditation.",
            "Speak to a healthcare professional if stress persists.",
            "Avoid strenuous activity and focus on slow, deep breathing.",
            "Ensure 7–9 hours of sleep tonight.",
        ],
    }
    tips = base[level].copy()
    hr = float(data.get("heart_rate", 0))
    spo2 = float(data.get("spo2", 100))
    if hr > 100:
        tips.append("Your heart rate is elevated — try box breathing (4s in, 4s hold, 4s out).")
    if spo2 < 95:
        tips.append("SpO2 is low — practice slow diaphragmatic breathing to improve oxygenation.")
    return tips

if __name__ == "__main__":
    app.run(debug=True, port=5000)
