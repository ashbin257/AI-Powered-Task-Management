import pandas as pd
import joblib
import os

# Load vectorizer and models
vectorizer = joblib.load('models/tfidf_vectorizer.pkl')
priority_model = joblib.load('models/priority_classifier.pkl')
assignment_model = joblib.load('models/user_assigner.pkl')

# Load encoders
priority_encoder = joblib.load('models/priority_encoder.pkl')
user_encoder = joblib.load('models/user_encoder.pkl')

# Simulate new task input
new_tasks = pd.DataFrame({
    "Summary": [
        "Fix login issue on mobile app",
        "Set up CI/CD pipeline for frontend",
        "Refactor NLP pipeline for better accuracy"
    ],
    "Deadline": ["2025-07-01", "2025-07-03", "2025-07-05"]
})

# Vectorize the text input
X_new_text = vectorizer.transform(new_tasks['Summary'].fillna(""))

# Predict numeric priority and user labels
predicted_priorities = priority_model.predict(X_new_text)
predicted_users = assignment_model.predict(X_new_text)

# Decode labels
decoded_priorities = priority_encoder.inverse_transform(predicted_priorities)
decoded_users = user_encoder.inverse_transform(predicted_users)

# Add predictions to DataFrame
new_tasks['Predicted Priority'] = decoded_priorities
new_tasks['Assigned User'] = decoded_users

# Save to CSV
output_path = "inference_results.csv"
new_tasks.to_csv(output_path, index=False)

# Display results
print("\n🔮 Inference Results:\n")
print(new_tasks[['Summary', 'Predicted Priority', 'Assigned User']])
print(f"\n✅ Inference results saved to: {output_path}")
