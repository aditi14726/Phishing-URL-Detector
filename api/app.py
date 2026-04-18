# import sys
#import os
#sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'model'))

#import pickle
#import pandas as pd
#from flask import Flask, request, jsonify
#from feature_extractor import FeatureExtractor

#app = Flask(__name__)

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'model'))

import pickle
import pandas as pd
from flask import Flask, request, jsonify
from flask_cors import CORS
from feature_extractor import FeatureExtractor

app = Flask(__name__)
CORS(app)

# Load the trained model
MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'model', 'model.pkl')

def load_model():
    if os.path.exists(MODEL_PATH):
        with open(MODEL_PATH, 'rb') as f:
            return pickle.load(f)
    return None

model = load_model()

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    if not data or 'url' not in data:
        return jsonify({'error': 'No URL provided'}), 400

    url = data['url']

    try:
        extractor = FeatureExtractor(url)
        features = extractor.extract_all()
        df = pd.DataFrame([features])

        if model is None:
            return jsonify({'error': 'Model not trained yet'}), 500

        score = float(model.predict_proba(df)[0][1])
        prediction = 'phishing' if score > 0.5 else 'safe'

        # Get top contributing features
        feature_names = list(features.keys())
        feature_values = list(features.values())
        top_features = sorted(
            zip(feature_names, feature_values),
            key=lambda x: abs(x[1]) if isinstance(x[1], (int, float)) else 0,
            reverse=True
        )[:3]

        return jsonify({
            'url': url,
            'verdict': prediction,
            'score': round(score, 3),
            'top_features': [
                {'feature': f, 'value': v} for f, v in top_features
            ]
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'model_loaded': model is not None})

if __name__ == '__main__':
    app.run(debug=True, port=5000)