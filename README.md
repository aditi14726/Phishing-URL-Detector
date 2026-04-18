# Phishing URL Detector

A real-time phishing URL detection system that uses Machine Learning (XGBoost) to classify URLs as safe or phishing — deployed as a Chrome browser extension with a Flask API backend.

## Features
- Detects phishing URLs in real-time as you browse
- Explains WHY a URL is flagged (top suspicious features)
- Confidence score for every prediction
- Lightweight Chrome extension with clean UI
- REST API backend built with Flask

## Architecture
## Tech Stack
| Layer | Tools |
|---|---|
| ML Model | XGBoost, scikit-learn, SHAP |
| Feature Extraction | Python, tldextract, dnspython, python-whois |
| Backend API | Flask, flask-cors |
| Frontend | Chrome Extension (Manifest V3) |

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/aditi14726/Phishing-URL-Detector.git
cd Phishing-URL-Detector
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\Activate.ps1        # Windows
source venv/bin/activate          # Mac/Linux
```

### 3. Install dependencies
```bash
pip install xgboost scikit-learn shap flask flask-cors tldextract dnspython requests python-whois
```

### 4. Train the model
```bash
python model/train.py
```

### 5. Start the Flask API
```bash
python api/app.py
```

### 6. Load the Chrome Extension
1. Open Chrome and go to `chrome://extensions`
2. Enable **Developer mode**
3. Click **Load unpacked**
4. Select the `extension/` folder

## Usage
1. Make sure the Flask API is running on `http://127.0.0.1:5000`
2. Click the extension icon on any webpage
3. The extension will show a verdict — **SAFE** or **PHISHING DETECTED** — with a confidence score and the top suspicious features

## How It Works
The model extracts 13 features from every URL:
- **Lexical** — URL length, digit ratio, special characters, entropy, use of shorteners
- **Host-based** — domain age, DNS records, subdomain count
- **Structural** — presence of IP address, @ symbol, double slashes

These features are fed into an XGBoost classifier trained on a labelled dataset of phishing and legitimate URLs.

## Project Structure

## Contributing
Pull requests are welcome! Feel free to open an issue for bugs or feature suggestions.

## License
MIT License
