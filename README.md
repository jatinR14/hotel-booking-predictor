# 🏨 Hotel Booking Cancellation Predictor

A machine learning web application that predicts whether a hotel booking will be **cancelled or honoured**, built with Flask and trained on real-world hotel booking data.

---

## 📌 Project Overview

The hospitality industry faces major challenges due to last-minute cancellations affecting revenue and planning. This project analyzes historical hotel booking data and deploys a trained ML model via a Flask web interface to predict cancellation likelihood in real time.

---

## 🚀 Live Demo

> Run locally by following the setup instructions below.

---

## 🧠 Models Used

| Model | Accuracy | Notes |
|---|---|---|
| ✅ Random Forest | **83.27%** | Best overall performance, deployed as primary model |
| Logistic Regression | ~78% | Simpler, faster but lower recall on cancellations |
| Decision Tree | ~80% | Interpretable but prone to overfitting |

**Random Forest** was selected as the recommended model due to its superior accuracy, better handling of class imbalance, and robustness against overfitting.

---

## 📁 Project Structure

```
hotel-booking-predictor/
│
├── ML/
│   ├── app.py                  # Flask backend
│   └── templates/
│       └── index.html          # Frontend UI
│
├── Classification_Hotel_booking_final.ipynb    # EDA & Analysis
├── Classification_Hotel_booking_updated.ipynb  # Model Training
├── hotel_bookings.csv                          # Dataset
├── requirements.txt
└── README.md
```

> ⚠️ **Note:** The trained model `.pkl` files are NOT included in this repo due to GitHub's 100MB file size limit. Download them separately — see below.

---

## 📦 Download Trained Models

The 4 required `.pkl` files must be placed inside the `ML/` folder before running the app.

📥 **[Download models from Google Drive](https://drive.google.com/drive/folders/1rV3U7vvdeQLPyHZd7YbCAEaYR010AVBH?usp=drive_link)**

Files to download:
- `model.pkl` — Random Forest Classifier
- `model_logreg.pkl` — Logistic Regression
- `model_xgb.pkl` — Decision Tree Classifier
- `model_features.pkl` — Feature names list

Place all 4 files inside the `ML/` folder.

---

## ⚙️ Setup & Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/jatinR14/hotel-booking-predictor.git
cd hotel-booking-predictor
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Download and place model files

Download the `.pkl` files from the Google Drive link above and place them in the `ML/` folder.

### 4. Run the app

```bash
cd ML
python app.py
```

### 5. Open in browser

```
http://127.0.0.1:5000
```

---

## 🖥️ Features

- 🔮 Predict booking cancellation with probability score
- 🤖 Choose between 3 ML models (Random Forest, Logistic Regression, Decision Tree)
- 📊 Clean and interactive UI
- ⚡ Real-time prediction via Flask backend

---

## 📊 Dataset

- **Source:** [Kaggle — Hotel Booking Demand Dataset](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand)
- **Records:** 119,390 hotel bookings
- **Target Variable:** `is_canceled` (0 = Honoured, 1 = Cancelled)

Key features used: lead time, arrival month, number of adults/children, deposit type, customer type, booking changes, previous cancellations, and more.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| ML Models | Scikit-learn, XGBoost |
| Data Processing | Pandas, NumPy |
| Frontend | HTML, CSS, JavaScript |
| Model Persistence | Joblib |

---

## 👨‍💻 Team

Developed as part of a college academic project at **Vidyalankar Institute of Technology**, T.E. Information Technology.

---

## 📄 License

This project is for educational purposes only.
