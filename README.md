🌾 Krishi Sakhi – AI-Based Crop Recommendation System (Kerala)

Krishi Sakhi is a machine learning–powered crop advisory system designed specifically for Kerala’s agro-climatic conditions.
It helps farmers choose the best crop based on soil nutrients, pH, weather, district, and soil type.

This repo contains:

✔ Synthetic Kerala crop dataset

✔ ML Pipeline (preprocessing + encoding + Random Forest)

✔ Model comparison across 7 ML algorithms

✔ Flask web application for real-time prediction

✔ Crop images + UI in Kerala theme

🚀 Features
1️⃣ ML-Powered Crop Recommendation

Input features:

🌡 Temperature

🌧 Rainfall

🌱 pH value

🔬 Soil Nutrients (N, P, K)

🗺 District (Kerala)

🧱 Soil Type

Output:

Recommended crop from:
Paddy, Coconut, Banana, Pepper, Rubber, Arecanut, Ginger, Turmeric, Tapioca, Cardamom

2️⃣ Machine Learning Pipeline

Label Encoding for crops

One-Hot Encoding for categorical features

Standard Scaling for continuous features

Random Forest classifier with hyperparameter tuning (GridSearchCV & RandomizedSearchCV)

3️⃣ High Accuracy

Achieved 100% accuracy on Kerala synthetic dataset

Comparison done with:

Logistic Regression

SVM

Decision Tree

KNN

Random Forest

AdaBoost

Gradient Boosting

Bagging Classifier

4️⃣ Flask Web App

Mobile-friendly frontend

Kerala-themed colors

Image preview of predicted crop

Clean UI to input all values

Instant crop recommendation

📂 Project Structure
KrishiSakhi-ML/
│
├── crop_recommendation/
│   ├── crop_prediction.ipynb             # Model building, training & evaluation
│   ├── kerala_dataset.ipynb              # Dataset generation + analysis
│   ├── data/
│   │   ├── kerala_crop_dataset.csv       # Final dataset
│   │   └── model/
│   │       ├── crop_rf_best_pipeline.joblib
│   │       └── label_encoder.joblib
│   ├── app.py                            # Flask backend
│   ├── static/
│   │   ├── style.css                     # Frontend styling
│   │   └── images/                       # Crop images
│   └── templates/
│       └── index.html                    # Main UI
│
└── README.md

🧠 ML Model Workflow
Step 1 — Dataset Creation

Created a realistic synthetic dataset for Kerala crops

Used district-wise rainfall/temp ranges & crop-specific soil requirements

Step 2 — Preprocessing

Encoded categorical features

Scaled numerical values

Train-test split (80/20)

Step 3 — Model Training

Compared 7 ML models

Selected Random Forest due to highest accuracy

Performed GridSearchCV tuning

Step 4 — Exported Best Pipeline

Saved using:

joblib.dump(model, "data/model/crop_rf_best_pipeline.joblib")

🌐 Flask App Usage
Run Locally
cd crop_recommendation
python app.py


Open your browser → http://127.0.0.1:5000

Inputs Required

pH

District

Soil Type

Nitrogen (N)

Phosphorus (P)

Potassium (K)

Temperature

Rainfall

Output

Best crop + image + UI highlight

🖼 UI Preview

(Add screenshot after running the app — I can help you capture the perfect one)

📌 Future Enhancements

Pest & Disease Detection using CNN (ResNet/MobileNet)

Real-time weather integration

Soil sensor integration

Regional languages (Malayalam voice assistant)

Bigger dataset with government sources

🤝 Contributing

Pull requests and suggestions are welcome!
This project is part of Smart India Hackathon 2025 – Kernel Team (Kerala Problem Statement).

📜 License

MIT License

👤 Author

Arpit Pandey
ML Lead – Kerala Krishi Sakhi
GitHub: https://github.com/Arpit16a
