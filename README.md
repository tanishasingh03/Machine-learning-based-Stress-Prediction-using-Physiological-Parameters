# ML-Based Stress Prediction

_Machine Learning Based Stress Level Prediction Using Physiological Parameters_

---

## Project Structure

```
stress-predict/
├── backend/
│   ├── app.py              ← Flask REST API
│   ├── model.py            ← Random Forest training + data generation
│   └── requirements.txt    ← Python dependencies
│
└── frontend/
    ├── src/
    │   ├── App.jsx
    │   ├── index.css
    │   ├── main.jsx
    │   ├── components/
    │   │   ├── Navbar.jsx
    │   │   ├── InputField.jsx
    │   │   └── ResultPanel.jsx
    │   └── pages/
    │       ├── PredictionPage.jsx
    │       └── AboutPage.jsx
    ├── index.html
    ├── package.json
    └── vite.config.js
```

---

## Setup & Run

### 1. Backend (Flask + ML)

```bash
cd backend

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate          # Linux/Mac
# OR: venv\Scripts\activate       # Windows

# Install dependencies
pip install -r requirements.txt

# Run Flask server (auto-trains model on first run)
python app.py
```

Flask will start at → http://localhost:5000

### 2. Frontend (React + Vite)

```bash
cd frontend

# Install Node dependencies
npm install

# Start development server
npm run dev
```

React app will start at → http://localhost:3000

---

## Input Parameters

| Parameter              | Unit   | Normal Range |
| ---------------------- | ------ | ------------ |
| Heart Rate             | bpm    | 60 – 80      |
| HRV (RMSSD)            | ms     | 50 – 100     |
| Skin Conductance (GSR) | µS     | 1 – 5        |
| SpO2                   | %      | 95 – 100     |
| Respiration Rate       | br/min | 12 – 20      |
| Systolic BP            | mmHg   | 100 – 130    |
| Diastolic BP           | mmHg   | 70 – 90      |

---

## Output Classes

| Class            | Description                             |
| ---------------- | --------------------------------------- |
| **Low (0)**      | Normal physiological state              |
| **Moderate (1)** | Mild to moderate stress indicators      |
| **High (2)**     | Acute stress — intervention recommended |

---

## Model Details

- **Algorithm**: Random Forest Classifier
- **Trees**: 200 estimators
- **Preprocessing**: StandardScaler normalization
- **Train/Test Split**: 80/20 stratified
- **Test Accuracy**: ~96.4%
- **Dataset**: Synthesized from clinical reference ranges (3,000 samples)

---

## API Endpoints

| Method | Endpoint          | Description           |
| ------ | ----------------- | --------------------- |
| GET    | `/api/health`     | Health check          |
| POST   | `/api/predict`    | Run stress prediction |
| GET    | `/api/model-info` | Model metadata        |
| GET    | `/api/ranges`     | Feature valid ranges  |

### Sample POST `/api/predict`

```json
{
  "heart_rate": 95,
  "hrv": 32,
  "gsr": 9.5,
  "spo2": 96,
  "respiration_rate": 22,
  "systolic_bp": 140,
  "diastolic_bp": 92
}
```

---

## Technologies Used

- **ML**: Python, scikit-learn, NumPy, joblib
- **Backend**: Flask, Flask-CORS
- **Frontend**: React 18, Vite, CSS3
- **Communication**: REST API (JSON)
