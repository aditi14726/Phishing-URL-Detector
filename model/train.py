import sys
import os
sys.path.append(os.path.dirname(__file__))

import pickle
import pandas as pd
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from feature_extractor import FeatureExtractor

# --- Sample dataset (phishing=1, safe=0) ---
urls = [
    ("https://google.com", 0),
    ("https://github.com", 0),
    ("https://facebook.com", 0),
    ("https://amazon.com", 0),
    ("https://microsoft.com", 0),
    ("https://stackoverflow.com", 0),
    ("https://wikipedia.org", 0),
    ("https://youtube.com", 0),
    ("https://linkedin.com", 0),
    ("https://twitter.com", 0),
    ("http://192.168.1.1/login", 1),
    ("http://bit.ly/3xPhish", 1),
    ("http://secure-paypal-login.com/verify", 1),
    ("http://amazon-security-alert.com/update", 1),
    ("http://login.facebook.com.phishing.net/auth", 1),
    ("http://appleid.apple.com.verify-account.tk", 1),
    ("http://xn--pple-43d.com/login", 1),
    ("http://paypal.com.account-verify.info/signin", 1),
    ("http://update-your-bank-account.com/login", 1),
    ("http://free-iphone-giveaway.xyz/claim", 1),
]

print("Extracting features from URLs...")
data = []
labels = []

for url, label in urls:
    try:
        features = FeatureExtractor(url).extract_all()
        data.append(features)
        labels.append(label)
        print(f"Done: {url}")
    except Exception as e:
        print(f"Skipped {url}: {e}")

df = pd.DataFrame(data)
print(f"\nDataset shape: {df.shape}")
print(df.head())

# --- Train/Test Split ---
X_train, X_test, y_train, y_test = train_test_split(
    df, labels, test_size=0.2, random_state=42
)

# --- Train Model ---
print("\nTraining XGBoost model...")
model = XGBClassifier(n_estimators=100, max_depth=4, random_state=42)
model.fit(X_train, y_train)

# --- Evaluate ---
y_pred = model.predict(X_test)
print(f"\nAccuracy: {accuracy_score(y_test, y_pred):.2f}")
print("\nClassification Report:")
print(classification_report(y_test, y_pred, zero_division=0))

# --- Save Model ---
model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
with open(model_path, 'wb') as f:
    pickle.dump(model, f)

print(f"\nModel saved to {model_path}")