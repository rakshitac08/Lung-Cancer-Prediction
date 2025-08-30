from flask import Flask, request, jsonify
import joblib
import pandas as pd
import os

app = Flask(__name__)

# Load the trained model
model_path = os.path.join("models", "trained_model.pkl")
model = joblib.load(model_path)

@app.route('/')
def home():
    return "🎉 Lung Cancer Prediction API is running!"

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        required_features = model.feature_names_in_.tolist()

        # Check for missing features
        missing = [feature for feature in required_features if feature not in data]
        if missing:
            return jsonify({'error': f'Missing features: {missing}'})

        input_data = pd.DataFrame([data])
        prediction = model.predict(input_data)

        # Label mapping
        label_map = {0: 'Low', 1: 'Medium', 2: 'High'}
        predicted_class = int(prediction[0])
        predicted_label = label_map.get(predicted_class, 'Unknown')

        return jsonify({"predicted_level": int(label)})
    except Exception as e:
        return jsonify({'error': str(e)})


if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0')
