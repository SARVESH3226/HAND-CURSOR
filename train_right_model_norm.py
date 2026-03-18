import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load normalized dataset
data = pd.read_csv("gesture_data_right_normalized.csv", header=None)

X = data.iloc[:, :-1]
y = data.iloc[:, -1]

print("Training samples:", len(X))

# Train model
model = RandomForestClassifier(n_estimators=200)

model.fit(X, y)

# Save model
joblib.dump(model, "right_model.pkl")

print("Right hand model trained successfully.")