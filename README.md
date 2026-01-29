# Phishing Website Detection (ML + Chrome Extension)

This project detects phishing websites using Machine Learning and provides
real-time warnings through a Chrome browser extension.

## 🔍 Features
- ML-based phishing detection (XGBoost)
- FastAPI backend for real-time predictions
- Chrome extension with popup & warning page
- Domain allowlist (trusted websites)
- Confidence-based decision logic

## 🧠 Machine Learning
- Features extracted from URLs (length, dots, symbols, keywords, HTTPS, etc.)
- Model: XGBoost Classifier
- Output: phishing / safe + confidence score

## 🖥 Backend
- Framework: FastAPI
- Endpoint: `/predict`
- Input: URL
- Output: prediction + confidence

## 🌐 Chrome Extension
- Automatically checks visited websites
- Shows popup with status
- Blocks page with warning if phishing detected

## 📦 Dataset
Public phishing & legitimate URL datasets were used.
(Datasets are not included due to size constraints.)

## ⚠️ Disclaimer
This tool assists users and should not be the sole security measure.

---

### 👤 Author
Avinash Sai
pragna sree
