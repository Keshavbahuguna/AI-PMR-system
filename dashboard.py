import streamlit as st
import requests

from auth import signup, login
from patient_records import add_patient, load_patients



# Session State for Login

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# Page Config

st.set_page_config(
    page_title="AI Medicine System",
    page_icon="💊",
    layout="centered",
)

st.title("🏥 AiPMR system")



# LOGIN / SIGNUP PAGE

if not st.session_state.logged_in:

    st.subheader("🔐 Doctor Authentication")

    choice = st.radio("Select Option:", ["Login", "Signup"])

    username = st.text_input("Doctor Username")
    password = st.text_input("Password", type="password")

    # ---------- SIGNUP ----------
    if choice == "Signup":
        if st.button("Create Account"):
            success, message = signup(username, password)

            if success:
                st.success(message)
                st.info("Now login with your credentials.")
            else:
                st.error(message)

    # ---------- LOGIN ----------
    elif choice == "Login":
        if st.button("Login"):
            success, message = login(username, password)

            if success:
                st.session_state.logged_in = True
                st.success(message)
                st.rerun()
            else:
                st.error(message)



# MAIN DASHBOARD AFTER LOGIN

else:

    # ---------------- Sidebar Menu ----------------
    st.sidebar.success("✅ Doctor Logged In")

    menu = st.sidebar.radio(
        "Navigation Menu:",
        ["AI Prediction", "Patient History", "About"]
    )

    # Logout Button
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

    
    # AI Prediction Page

    if menu == "AI Prediction":

        st.subheader("🧑‍⚕ Disease Prediction & Medicine Recommendation")

        col1, col2 = st.columns(2)

        with col1:
            patient_name = st.text_input("Patient Name")
            patient_age = st.number_input("Patient Age", min_value=1, max_value=120)

        with col2:
            symptoms = st.text_area("Enter Patient Symptoms")

        # Predict Button
        if st.button("🔍 Predict & Recommend"):

            if symptoms.strip() == "":
                st.error("⚠ Please enter symptoms.")
            else:
                try:
                    # Flask API URL
                    url = "http://127.0.0.1:5000/predict"
                    payload = {"symptoms": symptoms}

                    response = requests.post(url, json=payload)

                    # ✅ Correct Status Check
                    if response.status_code == 200:

                        result = response.json()

                        disease = result["predicted_disease"]
                        medicines = result["recommended_medicines"]

                        st.success("✅ AI Prediction Completed")

                        # Show Disease
                        st.write("### 🩺 Predicted Disease:")
                        st.info(disease)

                        # Show Medicines
                        st.write("### 💊 Recommended Treatment:")
                        for med in medicines:
                            st.write("💊", med)

                        # Save Patient Record
                        add_patient(
                            patient_name,
                            patient_age,
                            symptoms,
                            disease,
                            medicines
                        )

                        st.success("✅ Patient Record Saved Successfully!")

                    else:
                        st.error("❌ API Error: Flask not responding properly.")

                except Exception as e:
                    st.error("❌ Flask server not running. Start app.py first.")
                    st.write("Error:", e)

    
    # Patient History Page
    
    elif menu == "Patient History":

        st.subheader("📋 Patient Records (Daily List)")

        patients = load_patients()

        if len(patients) == 0:
            st.warning("No patient records saved yet.")
        else:
            st.success(f"Total Patients Seen Today: {len(patients)}")

            for p in patients[::-1]:
                st.markdown("---")
                st.write(f"🕒 Date: {p['date']}")
                st.write(f"👤 Patient: {p['name']} (Age: {p['age']})")
                st.write(f"🩺 Disease: {p['predicted_disease']}")
                st.write(f"💊 Treatment: {', '.join(p['recommended_medicines'])}")

    
    # About Page
    
    elif menu == "About":

        st.subheader("📖 About This Project")

        st.write("""
        ### AI-Based Personalized Medicine Recommender System

        Features:
                 
        ✅ Doctor Login/Signup  
        ✅ AI Disease Prediction from Symptoms  
        ✅ Medicine Recommendation  
        ✅ Patient Records Saved Automatically  
        ✅ Daily Patient History Dashboard  

        Future Scope:
        - SQL Database Integration  
        - Drug Interaction Alerts  
        - PDF Prescription Reports  
        """)

