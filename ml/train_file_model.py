import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


# Load dataset
data = pd.read_csv("ml/dataset/file_based_dataset.csv")


# Encode extension column
data["Extension"] = data["Extension"].astype("category").cat.codes


# Features and target
X = data.drop(["File_Name", "Label"], axis=1)
y = data["Label"]


# Encode label
y = y.map({"Benign": 0, "Ransomware": 1})


# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# Train model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)


# Evaluate
y_pred = model.predict(X_test)

acc = accuracy_score(y_test, y_pred) * 100

print(f"File-Based Model Accuracy: {acc:.2f}%")


# Save model
joblib.dump(model, "ml/model/file_model.pkl")

print("File model saved!")
