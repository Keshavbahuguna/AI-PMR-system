import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

# Load dataset
data = pd.read_csv("dataset/symptom_disease.csv")

X = data["Symptoms"]
y = data["Disease"]

# Convert text symptoms into vectors
vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(X)

# Train ML model
model = LogisticRegression()
model.fit(X_vec, y)

# Save model + vectorizer
joblib.dump(model, "disease_model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")

print("✅ AI Disease Prediction Model Trained Successfully!")
