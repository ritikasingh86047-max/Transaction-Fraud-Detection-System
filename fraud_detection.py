import streamlit as st
import pandas as pd
import joblib
import os

st.set_page_config(page_title="Fraud Detection App", layout="centered")

st.title("💳 Online Fraud Detection System")
st.write("Enter the transaction details below to check if it is fraudulent or legitimate.")

# Model load karne ka sahi path
@st.cache_resource
def load_model():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(current_dir, "fraud_detection_pipeline.pkl")
    return joblib.load(model_path)

try:
    model = load_model()
except Exception as e:
    st.error(f"Model File Error: {e}")

st.header("Transaction Inputs")

transaction_type = st.selectbox(
    "Transaction Type", 
    ["PAYMENT", "TRANSFER", "CASH_OUT", "DEBIT", "CASH_IN"]
)

amount = st.number_input("Amount", min_value=0.0, value=0.0, step=100.0)
oldbalanceOrg = st.number_input("Old Balance (Sender)", min_value=0.0, value=0.0, step=100.0)
newbalanceOrig = st.number_input("New Balance (Sender)", min_value=0.0, value=0.0, step=100.0)
oldbalanceDest = st.number_input("Old Balance (Receiver)", min_value=0.0, value=0.0, step=100.0)
newbalanceDest = st.number_input("New Balance (Receiver)", min_value=0.0, value=0.0, step=100.0)

if st.button("Predict Fraud Status"):
    input_data = pd.DataFrame([{
        "type": transaction_type,
        "amount": amount,
        "oldbalanceOrg": oldbalanceOrg,
        "newbalanceOrig": newbalanceOrig,
        "oldbalanceDest": oldbalanceDest,
        "newbalanceDest": newbalanceDest
    }])

    try:
        prediction = model.predict(input_data)[0]
        st.subheader("Prediction Result:")
        if prediction == 1:
            st.error("🚨 **Warning:** High probability of Fraudulent Transaction!")
        else:
            st.success("✅ **Safe:** Legitimate Transaction.")
    except Exception as e:
        st.error(f"Error during prediction: {e}")