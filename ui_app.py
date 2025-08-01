import streamlit as st
import pandas as pd
import joblib
from datetime import date

# Load trained components
vectorizer = joblib.load('models/tfidf_vectorizer.pkl')
priority_model = joblib.load('models/priority_classifier.pkl')
priority_encoder = joblib.load('models/priority_encoder.pkl')
assignment_model = joblib.load('models/user_assigner.pkl')
user_encoder = joblib.load('models/user_encoder.pkl')

# Set Streamlit page config
st.set_page_config(page_title="AI Task Manager", layout="centered")

# App title
st.title("🧠 AI Task Manager")
st.markdown("Automatically classify task **priority** and assign a **user** based on task summary.")

# Task input form
with st.form("task_form"):
    summary = st.text_area("✏️ Task Summary", "")
    deadline = st.date_input("📅 Deadline", value=date.today())
    submitted = st.form_submit_button("Predict")

    if submitted:
        if summary.strip() == "":
            st.warning("Please enter a task summary.")
        else:
            # Vectorize input
            X_input = vectorizer.transform([summary])

            # Predict priority and user
            pred_priority = priority_encoder.inverse_transform(priority_model.predict(X_input))[0]
            pred_user = user_encoder.inverse_transform(assignment_model.predict(X_input))[0]

            # Display result
            st.success("✅ Prediction complete!")
            st.write("### 🧾 Predicted Results:")
            st.markdown(f"- **Priority**: `{pred_priority}`")
            st.markdown(f"- **Assigned To**: `{pred_user}`")
