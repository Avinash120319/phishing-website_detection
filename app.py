# from fastapi import FastAPI
# from urllib.parse import urlparse
# import pandas as pd
# import joblib

# from feature_extraction import extract_features, FEATURE_ORDER
# from trusted_domains import is_trusted
# from suspicious_domains import is_suspicious

# app = FastAPI()

# model = joblib.load("phishing_model.pkl")

# @app.post("/predict")
# def predict(url: str):
#     parsed = urlparse(url)
#     domain = parsed.hostname or ""

#     # 1️⃣ TRUSTED DOMAINS — FORCE SAFE
#     if is_trusted(domain):
#         return {
#             "url": url,
#             "prediction": "safe",
#             "confidence": 0.99,
#             "source": "trusted_list"
#         }

#     # 2️⃣ SUSPICIOUS DOMAINS — FORCE PHISHING
#     if is_suspicious(domain):
#         return {
#             "url": url,
#             "prediction": "phishing",
#             "confidence": 0.99,
#             "source": "blocked_list"
#         }

#     # 3️⃣ ML MODEL
#     features = extract_features(url)
#     X = pd.DataFrame([[features[f] for f in FEATURE_ORDER]], columns=FEATURE_ORDER)

#     prob = float(model.predict_proba(X)[0][1])
#     prediction = "phishing" if prob >= 0.7 else "safe"

#     return {
#         "url": url,
#         "prediction": prediction,
#         "confidence": round(prob, 3),
#         "source": "ml_model"
#     }
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import joblib

from feature_extraction import extract_features, FEATURE_ORDER
from trusted_domains import is_trusted
from suspicious_domains import is_suspicious

app = FastAPI(title="Phishing Detection API")

# Allow Chrome extension
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model
model = joblib.load("phishing_model.pkl")

@app.get("/")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(url: str = Query(...)):
    domain = url.split("/")[2] if "://" in url else url

    # Trusted override
    if is_trusted(domain):
        return {
            "prediction": "safe",
            "confidence": 0.99,
            "source": "trusted_list"
        }

    # Suspicious override
    if is_suspicious(domain):
        return {
            "prediction": "phishing",
            "confidence": 0.95,
            "source": "blocklist"
        }

    # ML prediction
    features = extract_features(url)
    X = pd.DataFrame([[features[f] for f in FEATURE_ORDER]], columns=FEATURE_ORDER)

    prob = float(model.predict_proba(X)[0][1])

    return {
        "prediction": "phishing" if prob >= 0.5 else "safe",
        "confidence": round(prob, 3),
        "source": "ml_model"
    }
