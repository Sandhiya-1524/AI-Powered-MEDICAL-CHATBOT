import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os

# -------------------------------
# 🟢 Streamlit Page Configuration
# -------------------------------
st.set_page_config(
    page_title="AI-Powered Medical Chatbot",
    page_icon="🩺",
    layout="wide"
)

# -------------------------------
# 🟢 Load Pre-trained Model
# -------------------------------
@st.cache_resource
def load_model():
    model_path = "medical_model.pkl"  # Change if needed
    if os.path.exists(model_path):
        with open(model_path, "rb") as file:
            model = pickle.load(file)
        return model
    else:
        return None

model = load_model()

# -------------------------------
# 🟢 Initialize Session State
# -------------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# -------------------------------
# 🟢 Title & Instructions
# -------------------------------
st.title("🩺 AI-Powered Medical Chatbot")
st.write("Ask me about your **symptoms** and I'll help predict possible conditions.")

# -------------------------------
# 🟢 Sidebar for Chat History
# -------------------------------
with st.sidebar:
    st.header("💬 Chat History")
    if st.session_state.chat_history:
        for i, msg in enumerate(st.session_state.chat_history):
            st.write(f"**You:** {msg['user']}")
            st.write(f"**Bot:** {msg['bot']}")
    else:
        st.info("No chats yet!")

# -------------------------------
# 🟢 Input Box
# -------------------------------
user_input = st.text_input("💡 Describe your symptoms here:")

# -------------------------------
# 🟢 Symptom-to-Disease Prediction Logic
# -------------------------------
def predict_disease(symptom_text):
    if not model:
        return "⚠️ No model found. Please train or provide a medical model."

    # Dummy example logic
    # Replace with actual NLP / ML model inference
    keywords = {
        "fever": "Flu or Viral Infection",
        "cough": "Common Cold or Bronchitis",
        "headache": "Migraine or Dehydration",
        "chest pain": "Heart Problem or Anxiety",
        "stomach pain": "Gastritis or Food Poisoning"
    }

    for key, disease in keywords.items():
        if key in symptom_text.lower():
            return f"Possible Condition: **{disease}**. Please consult a doctor."

    return "I'm not sure 🤔. Please consult a healthcare professional."

# -------------------------------
# 🟢 Chatbot Response
# -------------------------------
if st.button("Ask"):
    print(user_input)

