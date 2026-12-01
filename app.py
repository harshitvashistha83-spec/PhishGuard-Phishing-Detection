from pathlib import Path
import joblib
import pandas as pd
import streamlit as st
from features import extract_features

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "models" / "phishguard_model.joblib"

st.set_page_config(page_title="PhishGuard", page_icon="🛡️", layout="centered")
st.title("🛡️ PhishGuard")
st.subheader("AI-Based Phishing Website Detection")
st.write("Enter a URL to analyse its visible lexical characteristics. The tool does not open or browse the submitted website.")

@st.cache_resource
def load_model():
    if not MODEL_PATH.exists():
        return None
    return joblib.load(MODEL_PATH)

model = load_model()
if model is None:
    st.warning("Model not found. Run `python train_model.py` first.")
else:
    url = st.text_input("Website URL", placeholder="https://example.com")
    if st.button("Analyse URL", type="primary"):
        if not url.strip():
            st.error("Please enter a URL.")
        else:
            features = extract_features(url)
            X = pd.DataFrame([features])
            prediction = int(model.predict(X)[0])
            probabilities = model.predict_proba(X)[0]
            phishing_index = list(model.classes_).index(1)
            confidence = float(probabilities[phishing_index])
            if prediction == 1:
                st.error("Prediction: Potential Phishing URL")
            else:
                st.success("Prediction: Likely Legitimate URL")
            st.metric("Model phishing score", f"{confidence*100:.1f}%")
            st.caption("Score is a model probability, not a guarantee or proof of safety.")
            with st.expander("View extracted features"):
                st.dataframe(pd.DataFrame([features]).T.rename(columns={0:"Value"}))
st.divider()
st.caption("Educational prototype. Always verify domains independently and use browser/security protections.")
