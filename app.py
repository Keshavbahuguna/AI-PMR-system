from flask import Flask, request, jsonify
from model import recommend_medicine, predict_disease

app = Flask(__name__)

# -------------------------------------------------
# HOME ROUTE (API Status Check)
# -------------------------------------------------
@app.route("/")
def home():
    return jsonify({
        "message": "AI Personalized Medicine Recommender API is Running",
        "status": "Active",
        "available_endpoints": {
            "/predict": "POST → Predict disease from symptoms + recommend medicines"
        }
    })


# -------------------------------------------------
# AI Disease Prediction + Medicine Recommendation
# -------------------------------------------------
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        # Validate symptoms input
        if "symptoms" not in data or data["symptoms"].strip() == "":
            return jsonify({
                "status": "Error",
                "message": "Symptoms are required for prediction!"
            }), 400

        symptoms = data["symptoms"].strip()

        # AI Model Prediction
        predicted_disease = predict_disease(symptoms)

        # Medicine Recommendation
        medicines = recommend_medicine(predicted_disease)

        return jsonify({
            "status": "Success",
            "input_symptoms": symptoms,
            "predicted_disease": predicted_disease,
            "recommended_medicines": medicines,
            "note": "Consult a certified doctor before final prescription."
        })

    except Exception as e:
        return jsonify({
            "status": "Failed",
            "message": "Something went wrong in AI Prediction System",
            "error": str(e)
        }), 500


# -------------------------------------------------
# RUN FLASK SERVER
# -------------------------------------------------
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
