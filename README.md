# ML Model Deployment with FastAPI & Streamlit

This project demonstrates an **end-to-end machine learning deployment pipeline** where a trained ML model (`.pkl`) is served using **FastAPI** and consumed through a **Streamlit frontend** for interactive predictions.
![alt text](image.png)

---

## 🚀 Features

- Serve a trained **scikit-learn model (.pkl)** using FastAPI
- Input validation and feature engineering with **Pydantic**
- Real-time prediction API
- **Streamlit frontend** for user-friendly interaction
- Clean separation of backend and frontend

---

## 🛠 Tech Stack

- Python
- FastAPI
- Streamlit
- Pydantic (v2)
- scikit-learn
- Pandas
- Uvicorn

---

## 📂 Project Structure

ml-model-deployment-fastapi/
│
├── main.py # FastAPI backend
├── model.pkl # Trained ML model
├── requirements.txt # Backend dependencies
│
├── frontend/
│ ├── app.py # Streamlit frontend
│
└── README.md

---

## ⚙️ Setup & Run

### 1️⃣ Create & activate virtual environment

```bash
python -m venv myenv
myenv\Scripts\activate
```

### Install backend dependencies

pip install -r requirements.txt

### Start FastAPI backend

python -m uvicorn main:app --reload

### Backend runs at:

http://127.0.0.1:8000

### Swagger UI::

http://127.0.0.1:8000/docs

4️⃣ Run Streamlit frontend

Open a new terminal (with venv activated):
cd frontend
streamlit run app.py

http://localhost:8501

Application Flow

User enters details in Streamlit UI

Streamlit sends request to FastAPI /predict endpoint

FastAPI loads the ML model and performs prediction

Prediction is returned and displayed in the UI
