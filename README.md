🌾 Krishi Sakhi – AI Crop Recommendation System (Kerala)

Krishi Sakhi is an AI-powered system that recommends the best crop for Kerala farmers based on soil nutrients, weather parameters, district, and soil type.
This repository contains the Machine Learning model, Flask web app, and Kerala-specific synthetic dataset.

🚀 Features
✔ Crop Recommendation using ML

Predicts the best-suited crop from:
Paddy, Coconut, Banana, Pepper, Rubber, Arecanut, Ginger, Turmeric, Tapioca, Cardamom

✔ ML Pipeline

One-Hot Encoding

Standard Scaling

Random Forest (best model)

Label Encoding for crop names

Hyperparameter tuning (GridSearchCV, RandomizedSearchCV)

✔ Flask Frontend

User-friendly UI

Kerala theme

Crop image displayed with prediction

📌 Dataset Features
Feature	Description
Temperature	In °C
Rainfall	In mm
pH	Soil pH
N, P, K	Nutrient values
District	Kerala-specific
Soil Type	Loamy, Laterite, Sandy, etc.
Crop	Target label

Dataset is synthetic but realistic, based on Kerala crop conditions.

KrishiSakhi-ML/
│
├── crop_recommendation/
│   ├── crop_prediction.ipynb
│   ├── kerala_dataset.ipynb
│   ├── data/
│   │   ├── kerala_crop_dataset.csv
│   │   └── model/
│   │       ├── crop_rf_best_pipeline.joblib
│   │       └── label_encoder.joblib
│   ├── app.py
│   ├── static/
│   │   ├── style.css
│   │   └── images/
│   │       ├── paddy.jpg
│   │       ├── coconut.jpg
│   │       ├── banana.jpg
│   │       ├── pepper.jpg
│   │       ├── rubber.jpg
│   │       ├── ginger.jpg
│   │       ├── turmeric.jpg
│   │       ├── tapioca.jpeg
│   │       ├── cardamom.jpg
│   │       └── arecanut.jpg
│   └── templates/
│       └── index.html
│
└── README.md


🧠 Machine Learning Workflow
1. Data Creation

Kerala-specific crops

Logical ranges for temperature, rainfall, nutrients

District-wise suitability

2. Preprocessing

OneHotEncoder (District, Soil type)

StandardScaler (numeric features)

Train–Test Split → 80/20

3. Model Training

Models tested:

Logistic Regression

SVM

Decision Tree

KNN

Random Forest

AdaBoost

Gradient Boosting

Bagging

Random Forest achieved 100% accuracy on synthetic dataset.

4. Saving the Pipeline

Saved using joblib:

crop_rf_best_pipeline.joblib
label_encoder.joblib

🌐 Running the Flask App
Install dependencies
pip install flask joblib scikit-learn pandas numpy

Run the app
cd crop_recommendation
python app.py


Open browser at:

http://127.0.0.1:5000/

🎨 UI Overview

Clean Kerala-themed interface

Input fields grouped logically

Crop image displayed after prediction

(Add screenshot from your project here later)

🔮 Future Enhancements

CNN-based pest detection

Real-time weather API

Soil sensor integration

Malayalam voice assistant

Larger real-world dataset

👤 Author

Arpit Pandey
ML Lead – Krishi Sakhi Project
GitHub: https://github.com/Arpit16a

📜 License

MIT License
