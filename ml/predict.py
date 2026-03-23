import joblib
import pandas as pd
import json
from blockchain_logger import log_incident



# ---------------- Load Models ----------------

feature_model = joblib.load("ml/model/feature_model.pkl")
file_model = joblib.load("ml/model/file_model.pkl")


# ---------------- Encoding Maps ----------------

file_type_map = {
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


# =================================================
# Feature Based Prediction
# =================================================

def predict_feature(features):

    encoded = {
        "File_Size_KB": features["File_Size_KB"],
        "File_Type": file_type_map[features["File_Type"]],
        "Registry_Changes": features["Registry_Changes"],
        "Process_Actions": features["Process_Actions"],
        "Network_Activity": network_map[features["Network_Activity"]],
        "Encryption_Activity": encryption_map[features["Encryption_Activity"]]
    }

    df = pd.DataFrame([encoded])

    pred = feature_model.predict(df)[0]

    # 0 = Benign | 1 = Ransomware (fixed mapping)
    if pred == 1:

        log_data = {
            "detection_type": "FeatureBased",
            "model": "XGBoost",
            "features": features
        }
        print("🚨 Logging to blockchain now...")


        log_incident(
            "FeatureBased",
            "XGBoost",
            "System_Activity",   # or file name if available
            json.dumps(log_data)
        )

        return "Ransomware"
    else:
        return "Benign"


# =================================================
# File Based Prediction (Hybrid)
# =================================================

def predict_file(features):
    file_name = features.get("File_Name", "Unknown_File")

    # Rule: High entropy
    if features["Entropy"] >= 7.2:

        log_data = {
            "detection_type": "FileBased",
            "model": "RandomForest",
            "file_name": file_name,
            "extension": features["Extension"],
            "entropy": features["Entropy"]
        }
        print("🚨 Logging to blockchain now...")


        log_incident(
            "FileBased",
            "RandomForest",
            file_name,
            json.dumps(log_data)
        )
        return "Ransomware"

    df = pd.DataFrame([features])

    # ❗ Drop File_Name (model was not trained with it)
    if "File_Name" in df.columns:
        df = df.drop(columns=["File_Name"])

    # Encode Extension
    df["Extension"] = df["Extension"].astype("category").cat.codes

    pred = file_model.predict(df)[0]

    if pred == 1:

        log_data = {
            "detection_type": "FileBased",
            "model": "RandomForest",
            "file_name": file_name,
            "extension": features["Extension"],
            "entropy": features["Entropy"]
        }

        log_incident(
            "FileBased",
            "RandomForest",
            file_name,
            json.dumps(log_data)
        )

        return "Ransomware"

    else:
        return "Benign"
