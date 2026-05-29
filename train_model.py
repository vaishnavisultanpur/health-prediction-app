import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Sample dataset
data = {
    'glucose': [80, 120, 140, 90, 160, 200],
    'haemoglobin': [13, 11, 10, 14, 9, 8],
    'cholesterol': [180, 220, 250, 170, 260, 300],
    'condition': [
        'Healthy',
        'Pre-Diabetes',
        'Diabetes Risk',
        'Healthy',
        'High Risk',
        'Critical'
    ]
}

df = pd.DataFrame(data)

X = df[['glucose', 'haemoglobin', 'cholesterol']]
y = df['condition']

model = RandomForestClassifier()
model.fit(X, y)

joblib.dump(model, 'models/health_model.pkl')

print("Model trained successfully!")