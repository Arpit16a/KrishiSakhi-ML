from flask import Flask, render_template, request
import joblib
import numpy as np
import os

# Initialize Flask
app = Flask(__name__)

# Load trained model and label encoder
model_path = os.path.join('data', 'model', 'crop_rf_best_pipeline.joblib')
le_path = os.path.join('data', 'model', 'label_encoder.joblib')

model = joblib.load(model_path)
label_encoder = joblib.load(le_path)

# Home route
@app.route('/')
def home():
    return render_template('index.html')

# Prediction route
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Collect form inputs
        ph = float(request.form['ph'])
        district = request.form['district']
        soil = request.form['soil']
        n = float(request.form['n'])
        p = float(request.form['p'])
        k = float(request.form['k'])
        temp = float(request.form['temp'])
        rainfall = float(request.form['rain'])

        # Arrange in same order as model training
        sample = {
            'pH': [ph],
            'District': [district],
            'Soil_Type': [soil],
            'N': [n],
            'P': [p],
            'K': [k],
            'Temperature': [temp],
            'Rainfall': [rainfall]
        }

        import pandas as pd
        sample_df = pd.DataFrame(sample)

        # Make prediction
        pred_idx = model.predict(sample_df)[0]
        try:
            pred_crop = label_encoder.inverse_transform([pred_idx])[0]
        except:
            pred_crop = pred_idx  # if already string

        return render_template('index.html', prediction=pred_crop)

    except Exception as e:
        return render_template('index.html', prediction=f"Error: {str(e)}")

if __name__ == '__main__':
    app.run(debug=True)
