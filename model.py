import pandas as pd
import os
import joblib

# ----------------------------------------
# Load Medicine Dataset Safely
# ----------------------------------------

def load_medicine_dataset():
    """
    Loads medicines dataset from CSV file.
    Returns DataFrame.
    """
    file_path = os.path.join("dataset", "medicines.csv")

    if not os.path.exists(file_path):
        raise FileNotFoundError("❌ medicines.csv file not found inside dataset folder!")

    data = pd.read_csv(file_path)

    if "Disease" not in data.columns or "Medicine" not in data.columns:
        raise ValueError("❌ medicines.csv must contain 'Disease' and 'Medicine' columns!")

    return data


# Load dataset once
medicine_data = load_medicine_dataset()


# ----------------------------------------
# Load AI Disease Prediction Model
# ----------------------------------------

def load_ai_model():
    """
    Loads trained ML model and vectorizer.
    """
    if not os.path.exists("disease_model.pkl") or not os.path.exists("vectorizer.pkl"):
        raise FileNotFoundError(
            "❌ AI model files not found! Please run train_model.py first."
        )

    model = joblib.load("disease_model.pkl")
    vectorizer = joblib.load("vectorizer.pkl")

    return model, vectorizer


# Load AI model once
disease_model, symptom_vectorizer = load_ai_model()


# ----------------------------------------
# Predict Disease from Symptoms (AI)
# ----------------------------------------

def predict_disease(symptoms: str):
    """
    Predicts disease based on patient symptoms using ML model.
    """
    if symptoms is None or symptoms.strip() == "":
        return "Invalid Symptoms Input"

    symptoms = symptoms.strip().lower()

    # Convert symptoms text into vector
    symptoms_vec = symptom_vectorizer.transform([symptoms])

    # Predict disease
    prediction = disease_model.predict(symptoms_vec)[0]

    return prediction


# ----------------------------------------
# Recommend Medicines based on Disease
# ----------------------------------------

def recommend_medicine(disease_name: str):
    """
    Returns medicine list for predicted disease.
    """

    if disease_name is None or disease_name.strip() == "":
        return ["Invalid Disease Input"]

    disease_name = disease_name.strip().lower()

    # Filter dataset
    filtered = medicine_data[
        medicine_data["Disease"].str.lower() == disease_name
    ]

    if filtered.empty:
        return ["No medicine found for this disease"]

    # Return unique medicines
    medicines = filtered["Medicine"].unique().tolist()

    return medicines


# ----------------------------------------
# Testing Module (Optional)
# ----------------------------------------
if __name__ == "__main__":
    print("✅ Testing AI Model + Recommendation System")

    test_symptoms = "fever headache body pain"
    disease = predict_disease(test_symptoms)

    print("Predicted Disease:", disease)

    meds = recommend_medicine(disease)
    print("Recommended Medicines:", meds)
