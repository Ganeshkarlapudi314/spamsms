import streamlit as st
import joblib

# Load the model
model = joblib.load("sms_spam_model.pkl")

# Title
st.title("📱 SMS Spam Detection")

# User input
user_input = st.text_area("Enter your SMS message:")

# Predict
if st.button("Predict"):
    if user_input.strip() == "":
        st.warning("Please enter a message.")
    else:
        prediction = model.predict([user_input])
        label = "🚫 Spam" if prediction[0] == 1 else "✅ Ham (Not Spam)"
        st.subheader(f"Prediction: {label}")
