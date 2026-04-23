import json
import os
from datetime import datetime

PATIENT_FILE = "patients.json"


# Load patients
def load_patients():
    if not os.path.exists(PATIENT_FILE):
        return []

    with open(PATIENT_FILE, "r") as f:
        return json.load(f)


# Save patients
def save_patients(patients):
    with open(PATIENT_FILE, "w") as f:
        json.dump(patients, f, indent=4)


# Add new patient record
def add_patient(name, age, symptoms, disease, medicines):
    patients = load_patients()

    record = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "name": name,
        "age": age,
        "symptoms": symptoms,
        "predicted_disease": disease,
        "recommended_medicines": medicines
    }

    patients.append(record)
    save_patients(patients)

    return record
