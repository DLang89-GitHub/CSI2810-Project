# app.py is an independent Python application.
# When Streamlit runs it, it does not have access to the variables or imports created inside the notebook,
# so we import the libraries again and load the saved model from model.joblib.


from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

#  Load the trusted, trained artifact (cache across app reruns).
st.set_page_config(page_title="Layoff Stock Reaction Predictor")

# __file__ refers to the path of the currently running Python script, which is app.py
# .parent returns the folder containing that script.
@st.cache_resource # With caching, Streamlit can reuse the already-loaded model resource across reruns and user sessions.
def load_model():
    return joblib.load(Path(__file__).parent / "model.joblib")

try:
    bundle = load_model()
except FileNotFoundError:
    st.error("Model file missing. Run the save cell in findings.ipynb and upload model.joblib.")
    st.stop()
model = bundle["model"]
metrics = bundle["metrics"]





# Build the web interface and collect raw input values.
st.title("Layoff Stock Reaction Predictor")
st.caption("Educational demo using 2026 tech layoff data. Not financial advice.")
st.sidebar.header("Held-out test set")
st.sidebar.metric("RMSE", f"{metrics['rmse']:.2f} points")
st.sidebar.metric("R-Squared", f"{metrics['r2']:.3f}")
st.sidebar.metric("Baseline RMSE (average)", f"{metrics['baseline_rmse']:.2f} points")
st.sidebar.caption(f"Test rows: {metrics['test_rows']}")


# Streamlit form groups several input fields together.
# Instead of immediately sending each individual change to Python, the form allows users to enter all the values and submit them together.


with st.form("layoff"):
    left, right = st.columns(2)
    with left:
        ai_cited = st.selectbox("Did the company cite AI as a reason?", ["Yes", "No"])
    with right:
        pct_cut = st.number_input("Share of workforce cut (%)", 0.0, 100.0, 10.0)
    submitted = st.form_submit_button("Predict stock reaction") # Button



# Convert raw values to the two-column schema expected by the model.
if submitted:
    raw = pd.DataFrame([{
        "ai_cited": {"Yes": 1, "No": 0}[ai_cited],
        "pct_workforce_cut": pct_cut
    }])

    # The saved model makes the prediction.
    # This is where the web application communicates with the trained ML model.
    prediction = float(model.predict(raw)[0]) # Send the inputs to the saved model

    # Return the prediction to the user's web page.
    st.subheader("Prediction result")
    st.write("Predicted reaction:", "Stock goes up" if prediction > 0 else "Stock goes down")
    st.metric("Estimated stock change on layoff day", f"{prediction:+.2f}%")
