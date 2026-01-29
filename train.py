import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
from xgboost import XGBClassifier
import joblib

from feature_extraction import extract_features

# Load dataset safely
df = pd.read_csv("raw_urls_final.csv", low_memory=False)

# Ensure correct columns
df = df[["url", "label"]]

# Convert URL to string
df["url"] = df["url"].astype(str)

# Feature extraction (safe)
features = df["url"].apply(extract_features)

# Drop failed rows
mask = features.notnull()
X = pd.DataFrame(features[mask].tolist())
y = df.loc[mask, "label"]

print(f"Final usable samples: {len(X)}")

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Train XGBoost
model = XGBClassifier(
    n_estimators=200,
    max_depth=6,
    learning_rate=0.1,
    eval_metric="logloss",
    use_label_encoder=False
)

print("Training model...")
model.fit(X_train, y_train)

# Evaluation
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, model.predict(X_test)))

print("\nClassification Report:")
print(classification_report(y_test, model.predict(X_test)))

# Save model
joblib.dump(model, "phishing_model.pkl")
print("\n✅ Model trained and saved successfully")
