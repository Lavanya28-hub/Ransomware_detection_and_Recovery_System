import pandas as pd
import streamlit as st
import plotly.express as px
import os
import tempfile
import base64

from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB
from xgboost import XGBClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

from ml.predict import predict_file, predict_feature
from blockchain_logger import is_user_registered


# ===================================================
# 🔷 PAGE CONFIG
# ===================================================
st.set_page_config(page_title="ML Detection", layout="centered")


# ===================================================
# 🔷 BACKGROUND FUNCTION
# ===================================================
def set_ml_background(image_file):
    with open(image_file, "rb") as img:
        encoded = base64.b64encode(img.read()).decode()

    st.markdown(f"""
    <style>

    /* ===============================
       MAIN BACKGROUND IMAGE
    =============================== */
    .stApp {{
        background-image: url("data:image/png;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    /* DARK OVERLAY FOR READABILITY */
    .stApp::before {{
        content: "";
        position: fixed;
        inset: 0;
        background: rgba(0, 0, 0, 0.75);
        z-index: -1;
    }}

    /* ===============================
       MAIN CONTENT CONTAINER
    =============================== */
    .block-container {{
        background: rgba(0, 0, 0, 0.65);
        padding: 50px;
        border-radius: 18px;
        box-shadow: 0 10 25px rgba(0,150,255,0.4);
    }}

    /* ===============================
       HEADINGS
    =============================== */
    h1, h2, h3, h4 {{
        color: #ffffff !important;
        font-weight: 700 !important;
        text-shadow: 0 0 10px rgba(0,150,255,0.8);
    }}

    /* NORMAL TEXT */
    p, label, span, div {{
        color: #e2e8f0 !important;
        font-weight: 500;
    }}

    /* ===============================
       SIDEBAR (FOR LIGHT MODE FIX)
    =============================== */
    section[data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #0f172a, #020617) !important;
        color: #f0fafa !important;
        border-right: 2px solid #1e293b;
    }}

    section[data-testid="stSidebar"] * {{
        color: #f0fafa !important;
    }}

    /* ===============================
       FILE UPLOADER FIX (IMPORTANT)
    =============================== */

    div[data-testid="stFileUploader"] {{
        background-color: rgba(15, 23, 42, 0.95) !important;
        padding: 18px !important;
        border-radius: 14px !important;
        border: 2px solid #1e3a8a !important;
    }}

    /* Drag and Drop text */
    div[data-testid="stFileUploader"] span {{
        color: #5999f0 !important;
        font-weight: 600 !important;
    }}
    
    /* Browse button */
    div[data-testid="stFileUploader"] button {{
        background-color: #1e40af !important;
        color: white !important;
        border-radius: 10px !important;
        border: none !important;
        font-weight: 600 !important;
    }}

    /* Limit text */
    div[data-testid="stFileUploader"] small {{
        color: #93c5fd !important;
    }}
    /* ===============================
    DETECT BUTTON (VISIBLE + GLOW)
    =============================== */
    .stButton button {{
        background: linear-gradient(135deg, #00c6ff, #0072ff);
        color: white !important;
        border-radius: 12px;
        padding: 0.6rem 1.5rem;
        font-weight: 600;
        border: none;
        box-shadow: 0 0 15px #00c6ff;
        transition: 0.3s ease;
    }}

    .stButton button:hover {{
        transform: scale(1.05);
        box-shadow: 0 0 25px #00c6ff;
    }}


    /* ===============================
       ALERTS (CLEAR & BRIGHT)
    =============================== */

    div[data-testid="stAlert"]{{
        border-radius:16px !important;
        padding:18px !important;
        font-size:18px !important;
        font-weight:600 !important;
    }}

    /* SUCCESS MESSAGE */
    div[data-testid="stAlert"][class*="success"]{{
        background: linear-gradient(135deg,#00ff9d,#00c853) !important;
        color:#022c22 !important;
        box-shadow:0 0 20px rgba(0,255,157,0.6);
    }}

    /* ERROR MESSAGE */
    div[data-testid="stAlert"][class*="error"]{{
        background: linear-gradient(135deg,#ff4d4d,#b91c1c) !important;
        color:white !important;
        box-shadow:0 0 20px rgba(255,0,0,0.6);
    }}

    /* WARNING MESSAGE */
    div[data-testid="stAlert"][class*="warning"]{{
        background: linear-gradient(135deg,#facc15,#f59e0b) !important;
        color:black !important;
    }}

    /* ===============================
       JSON / FEATURE OUTPUT BOX
    =============================== */

    div[data-testid="stJson"] {{
        background-color: rgba(0, 0, 0, 0.9) !important;
        border-radius: 12px !important;
        padding: 15px !important;
        border: 1px solid #1e3a8a;
        }}
    /* ===============================
    EXTRACTED FEATURES BOX
    =============================== */

    div[data-testid="stJson"], 
    pre {{
        background: linear-gradient(145deg, #0f172a, #020617) !important;
        border-radius: 18px !important;
        padding: 25px !important;
        border: 1px solid rgba(0, 255, 255, 0.3);
        box-shadow: 0 0 25px rgba(0, 255, 255, 0.2);
        font-size: 16px !important;
    }}

    /* JSON Keys (Left side text like "File_Size_KB") */
    div[data-testid="stJson"] span:first-child {{
        color: #ffffff !important;
        font-weight: 600 !important;
    }}

    /* JSON Values DEFAULT (numbers etc.) */
    div[data-testid="stJson"] span {{
        color: #00ffff !important;
    }}

    /* Highlight suspicious values */
    div[data-testid="stJson"] span:contains("High"),
    div[data-testid="stJson"] span:contains("Full"),
    div[data-testid="stJson"] span:contains("7"),
    div[data-testid="stJson"] span:contains("8"),
    div[data-testid="stJson"] span:contains("9") {{
        color: #ff4d4d !important;
        font-weight: 700 !important;
    }}

    /* Copy button visibility fix */
    button[title="Copy to clipboard"] {{
        background-color: #1e40af !important;
        color: white !important;
        border-radius: 6px !important;
    }}

    /* Remove white inner background (important) */
    div[data-testid="stJson"] > div {{
    background: transparent !important;
    }}
    header[data-testid="stHeader"] {{
    background: transparent;
    }}


    </style>
    """, unsafe_allow_html=True)


set_ml_background("images/machine_learning.png")

st.title("🤖 Machine Learning Detection Interface")

# ===================================================
# 🔐 REGISTRATION CHECK
# ===================================================
if not is_user_registered():
    st.error("❌ You are not registered on the blockchain.")
    st.info("👉 Please go to the Registration page and register first.")
    st.stop()


# ===================================================
# 🔷 TOP NAVIGATION TABS (File Based Default)
# ===================================================
tab1, tab2, tab3 = st.tabs([
    "📁 File Based Detection",
    "🧠 Feature Based Detection",
    "📊 Dataset Evaluation"
])


# ===================================================
# 📁 FILE BASED DETECTION (DEFAULT TAB)
# ===================================================
with tab1:

    st.header("📁 File Based Detection")

    uploaded_file = st.file_uploader(
        "Upload File",
        type=["exe", "pdf", "txt", "zip", "rar", "doc", "docx", "py", "bat", "enc"]
    )

    if uploaded_file:

        temp_dir = tempfile.gettempdir()
        file_path = os.path.join(temp_dir, uploaded_file.name)

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success("File Uploaded Successfully!")

        extension = uploaded_file.name.split(".")[-1].lower()
        size_kb = round(os.path.getsize(file_path) / 1024, 2)

        # Dummy feature simulation
        if extension in ["txt", "pdf", "doc", "docx"]:
            encryption = "None"
            network = "Low"
            entropy = 4.5
            registry = 0
            process = 5
        else:
            encryption = "Full"
            network = "High"
            entropy = 7.8
            registry = 50
            process = 120

        features = {
            "File_Size_KB": size_kb,
            "Extension": extension,
            "Registry_Changes": registry,
            "Process_Actions": process,
            "Network_Activity": network,
            "Encryption_Activity": encryption,
            "Entropy": entropy
        }

        st.subheader("🔎 Extracted Features")
        st.json(features)

        if st.button("🔍 Detect File"):

            result = predict_file(features)

            if result == "Ransomware":
                st.markdown(f"""
                    <div style="
                    background:linear-gradient(135deg,#7f1d1d,#450a0a);
                    border-radius:18px;
                    padding:25px;
                    margin-top:20px;
                    box-shadow:0 0 30px rgba(255,0,0,0.6);
                    text-align:center;
                    ">

                    <h2 style="color:#ff4d4d;">🚨 RANSOMWARE DETECTED</h2>

                    <p style="font-size:20px;color:white;">
                    Threat Level : <b style="color:#ff0000;">HIGH</b>
                    </p>

                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                    <div style="
                    background:linear-gradient(135deg,#064e3b,#022c22);
                    border-radius:18px;
                    padding:25px;
                    margin-top:20px;
                    box-shadow:0 0 30px rgba(0,255,150,0.6);
                    text-align:center;
                    ">

                    <h2 style="color:#00ffa6;">✅ FILE IS SAFE</h2>

                    <p style="font-size:20px;color:white;">
                    Threat Level : <b style="color:#00ff9d;">LOW</b>
                    </p>

                    <p style="font-size:16px;color:#a7f3d0;">
                    No ransomware behaviour detected.
                    The file appears safe to open and use.
                    </p>

                    </div>
                    """, unsafe_allow_html=True)


# ===================================================
# 🧠 FEATURE BASED DETECTION
# ===================================================
with tab2:

    st.header("🧠 Feature Based Detection")

    col1, col2 = st.columns(2)

    with col1:
        file_size = st.number_input("File Size (KB)", 1, 10000, 500)
        registry = st.number_input("Registry Changes", 0, 100, 10)
        process = st.number_input("Process Actions", 1, 200, 20)

    with col2:
        file_type = st.selectbox("File Type", ["Executable", "Document", "Script"])
        network = st.selectbox("Network Activity", ["Low", "High"])
        encryption = st.selectbox("Encryption Activity", ["None", "Full"])

    if st.button("🔍 Detect"):

        features = {
            "File_Size_KB": file_size,
            "File_Type": file_type,
            "Registry_Changes": registry,
            "Process_Actions": process,
            "Network_Activity": network,
            "Encryption_Activity": encryption
        }

        result = predict_feature(features)

        if result == "Ransomware":
            st.error("🚨 Ransomware Detected!")
        else:
            st.success("✅ File is Safe")


# ===================================================
# 📊 DATASET EVALUATION
# ===================================================
with tab3:

    st.header("📊 Dataset Training & Evaluation")

    uploaded_csv = st.file_uploader("Upload CSV Dataset", type=["csv"])

    if uploaded_csv:

        df = pd.read_csv(uploaded_csv)
        st.success("Dataset Loaded Successfully")
        st.dataframe(df.head())

        if "Label" not in df.columns:
            st.error("Dataset must contain 'Label' column")
            st.stop()

        X = df.drop(columns=["Label", "filename"], errors="ignore")
        y = df["Label"]

# Encode labels for XGBoost compatibility
        label_encoder_y = LabelEncoder()
        y = label_encoder_y.fit_transform(y)

        # Encode categorical
        for col in X.select_dtypes(include="object"):
            X[col] = LabelEncoder().fit_transform(X[col])

        scaler = StandardScaler()
        X = pd.DataFrame(scaler.fit_transform(X), columns=X.columns)

        X_train, X_test, y_train, y_test = train_test_split(
            X, y,
            test_size=0.2,
            random_state=42,
            stratify=y
        )

        st.subheader("🧠 Select ML Models")

        c1, c2, c3 = st.columns(3)

        with c1:
            rf = st.toggle("🌲 Random Forest", True)
            svm = st.toggle("⚙️ SVM")

        with c2:
            knn = st.toggle("📍 KNN")
            dt = st.toggle("🌳 Decision Tree")

        with c3:
            lr = st.toggle("📈 Logistic Regression")
            xgb = st.toggle("🚀 XGBoost")

        models = {}

        if rf:
            models["Random Forest"] = RandomForestClassifier(n_estimators=100, random_state=42)
        if svm:
            models["SVM"] = SVC(C=0.8, kernel="rbf", probability=True)
        if knn:
            models["KNN"] = KNeighborsClassifier(n_neighbors=7)
        if dt:
            models["Decision Tree"] = DecisionTreeClassifier(max_depth=6, random_state=42)
        if lr:
            models["Logistic Regression"] = LogisticRegression(C=0.5, max_iter=500)
        if xgb:
            models["XGBoost"] = XGBClassifier(
                n_estimators=80,
                max_depth=6,
                learning_rate=0.1,
                eval_metric="logloss",
                use_label_encoder=False,
                random_state=42
            )

        if st.button("🚀 Train & Evaluate Dataset"):

            results = []

            for name, model in models.items():
                model.fit(X_train, y_train)
                preds = model.predict(X_test)

                results.append({
                    "Model": name,
                    "Accuracy": accuracy_score(y_test, preds),
                    "Precision": precision_score(y_test, preds, average="weighted"),
                    "Recall": recall_score(y_test, preds, average="weighted"),
                    "F1-Score": f1_score(y_test, preds, average="weighted")
                })

            results_df = pd.DataFrame(results)

            st.subheader("📋 Model Performance Table")
            st.dataframe(results_df)

            best = results_df.sort_values("Accuracy", ascending=False).iloc[0]
            st.success(f"🏆 Best Model: {best['Model']} (Accuracy = {best['Accuracy']:.2f})")

            # Accuracy Chart
            fig1 = px.bar(
                results_df,
                x="Model",
                y="Accuracy",
                text=results_df["Accuracy"].round(2),
                title="Accuracy Comparison of Models"
            )
            fig1.update_layout(template="plotly_dark", yaxis_range=[0, 1])
            st.plotly_chart(fig1, use_container_width=True)