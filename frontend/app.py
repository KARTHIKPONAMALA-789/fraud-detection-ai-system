import streamlit as st
import requests

st.set_page_config(page_title="Fraud Detection System", page_icon="💳")

st.title("💳 AI Fraud Detection System")

st.write("Enter transaction features to detect whether a transaction is fraudulent.")

features = st.text_area(
"Enter 30 comma-separated transaction values",
"0.1,-0.2,0.3,1.2,-0.4,0.5,-1.2,0.8,0.3,-0.1,0.2,0.4,-0.5,0.7,-0.6,0.3,0.2,-0.8,0.1,0.6,-0.3,0.2,0.1,-0.4,0.5,-0.2,0.3,0.6,0.2,120.5"
)

if st.button("🔍 Predict Transaction"):

```
try:
    url = "http://127.0.0.1:8000/predict"

    response = requests.post(
        url,
        data={"features": features}
    )

    result = response.json()

    prediction = result["prediction"]

    if prediction == "Fraud":
        st.error("⚠ Fraudulent Transaction Detected!")
    else:
        st.success("✅ Normal Transaction")

except:
    st.warning("⚠ API is not running. Please start the FastAPI server.")
```
