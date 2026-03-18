import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load right-hand dataset
data = pd.read_csv("gesture_data_right.csv", header=None)

X = data.iloc[:, :-1]
y = data.iloc[:, -1]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=200)
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("Right Hand Accuracy:", accuracy_score(y_test, pred))

joblib.dump(model, "right_model.pkl")

print("right_model.pkl saved successfully.")
