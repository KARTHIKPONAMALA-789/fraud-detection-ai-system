# 💳 AI-Powered Credit Card Fraud Detection System

## 🚀 Overview

This project is an end-to-end machine learning system that detects fraudulent credit card transactions.
It integrates a trained ML model with a FastAPI backend and a Streamlit web interface to provide real-time predictions.

---

## 🧠 Features

* Detects fraudulent vs normal transactions
* Real-time prediction using FastAPI
* Interactive web interface using Streamlit
* End-to-end ML pipeline (training → API → UI)
* Easy-to-use input system for testing transactions

---

## 🏗️ System Architecture

```
User (Streamlit UI)
        ↓
FastAPI Backend API
        ↓
Machine Learning Model
        ↓
Prediction (Fraud / Normal)
```

---

## 🛠️ Tech Stack

* Python
* Scikit-Learn
* FastAPI
* Streamlit
* NumPy
* Pandas
* Joblib

---

## 📂 Project Structure

```
fraud-detection-ai-system/
│
├── backend/        # FastAPI backend
├── frontend/       # Streamlit web app
├── model/          # Trained ML model (.pkl)
├── data/           # Dataset (not included in repo)
├── notebooks/      # Jupyter notebooks
├── .gitignore
└── README.md
```

---

## 📊 Dataset

The dataset used is the **Credit Card Fraud Detection dataset**.

👉 Download from:
https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

---

## ⚙️ Installation

### 1. Clone the repository

```
git clone https://github.com/KARTHIKPONAMALA-789/fraud-detection-ai-system.git
cd fraud-detection-ai-system
```

### 2. Create virtual environment

```
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

## ▶️ Running the Project

### Start FastAPI backend

```
uvicorn backend.app:app --reload
```

### Start Streamlit frontend

```
streamlit run frontend/app.py
```

---

## 🌐 API Endpoint

```
POST /predict
```

### Input:

* 30 comma-separated transaction features

### Output:

```
{
  "prediction": "Fraud"
}
```

---

## 📈 Future Improvements

* Use advanced models like XGBoost
* Handle class imbalance using SMOTE
* Add fraud probability score
* Deploy the application online
* Improve UI with dashboards and charts

---

## 👨‍💻 Author

**Karthik Ponamala**

GitHub: https://github.com/KARTHIKPONAMALA-789
LinkedIn: https://www.linkedin.com/in/kponamala200

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
