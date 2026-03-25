import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score


# Load dataset
data = pd.read_csv("ml/dataset/feature_based_dataset.csv")


# Encoding maps
file_map = {
    "Executable": 0,
    "Script": 1,
    "Document": 2,
    "Archive": 3
}

network_map = {
    "Low": 0,
    "High": 1
}

encryption_map = {
    "None": 0,
    "Full": 1
}


# Encode categorical columns
data["File_Type"] = data["File_Type"].map(file_map)
data["Network_Activity"] = data["Network_Activity"].map(network_map)
data["Encryption_Activity"] = data["Encryption_Activity"].map(encryption_map)


# Encode label (IMPORTANT)
data["Label"] = data["Label"].map({
    "Benign": 0,
    "Ransomware": 1
})


# Split data
X = data.drop("Label", axis=1)
y = data["Label"]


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
pred = model.predict(X_test)

acc = accuracy_score(y_test, pred) * 100

print(f"Feature Model Accuracy: {acc:.2f}%")


# Save model
joblib.dump(model, "ml/model/feature_model.pkl")

print("Feature model saved successfully!")
