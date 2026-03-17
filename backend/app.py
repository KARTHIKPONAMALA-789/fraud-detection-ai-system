from fastapi import FastAPI, Form
import joblib
import numpy as np

app = FastAPI()

# Load trained ML model
model = joblib.load("model/fraud_model.pkl")


@app.get("/")
def home():
    return {"message": "Fraud Detection API Running"}


@app.post("/predict")
def predict(features: str = Form(...)):

    # Convert comma-separated string to list of floats
    features_list = [float(x) for x in features.split(",")]

    # Convert list to numpy array
    sample = np.array(features_list).reshape(1, -1)

    # Make prediction
    prediction = model.predict(sample)

    if prediction[0] == 1:
        return {"prediction": "Fraud"}
    else:
        return {"prediction": "Normal"}