import streamlit as st
import subprocess
import base64

st.set_page_config(page_title="Memory Acquisition", layout="centered")

st.title("💾 Memory Acquisition (FTK Imager)")

# ---------------- BACKGROUND FUNCTION ----------------
def set_memory_background(image_file):
    with open(image_file, "rb") as img:
        encoded = base64.b64encode(img.read()).decode()

    st.markdown(
    f"""
    <style>

    /* ===============================
       MAIN BACKGROUND (MATCH ML THEME)
    =============================== */
    .stApp {{
        background-image: url("data:image/png;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    /* DARK OVERLAY */
    .stApp::before {{
        content: "";
        position: fixed;
        inset: 0;
        background: rgba(0, 0, 0, 0.80);
        z-index: -1;
    }}

    /* ===============================
       MAIN CONTAINER
    =============================== */
    .block-container {{
        background: rgba(0, 0, 0, 0.65);
        padding: 45px;
        border-radius: 18px;
        box-shadow: 0 0 30px rgba(0,150,255,0.3);
    }}

    /* ===============================
       HEADINGS
    =============================== */
    h1, h2, h3, h4 {{
        color: #ffffff !important;
        font-weight: 700 !important;
        text-shadow: 0 0 10px rgba(0,150,255,0.7);
    }}

    /* NORMAL TEXT */
    p, label {{
        color: #e2e8f0 !important;
        font-size: 16px;
    }}

    /* ===============================
       SIDEBAR (MATCH ML PAGE)
    =============================== */
    section[data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #0f172a, #020617) !important;
        border-right: 2px solid #1e293b;
    }}

    section[data-testid="stSidebar"] * {{
        color: #f0fafa !important;
    }}

    /* ===============================
       INSTRUCTION BOX (DARK VERSION)
    =============================== */
    .instruction-box {{
        background: linear-gradient(145deg, #0f172a, #020617);
        padding: 22px;
        border-radius: 16px;
        margin-top: 25px;
        border: 1px solid rgba(0,255,255,0.3);
        box-shadow: 0 0 20px rgba(0,255,255,0.2);
    }}

    .instruction-box h4 {{
        color: #00ffff !important;
        font-weight: 700;
        margin-bottom: 12px;
    }}

    .instruction-box p {{
        color: #e2e8f0 !important;
        font-size: 15px;
        margin: 6px 0;
    }}
    /* ===============================
    BUTTON STYLE (FTK IMAGER)
    =============================== */

    .stButton button {{
        background: linear-gradient(135deg, #00c6ff, #0072ff) !important;
        color: white !important;
        border-radius: 12px !important;
        padding: 0.6rem 1.5rem !important;
        font-weight: 600 !important;
        border: none !important;
        box-shadow: 0 0 15px #00c6ff !important;
        transition: 0.3s ease !important;
    }}

    /* Hover effect */
    .stButton button:hover {{
        transform: scale(1.05);
        box-shadow: 0 0 25px #00c6ff !important;
    }}
    header[data-testid="stHeader"] {{
    background: transparent;
    }}

    </style>
    """,
    unsafe_allow_html=True
)

# Apply background
set_memory_background("images/memory.png")

# ---------------- BUTTON ----------------
if st.button("Open FTK Imager"):
    subprocess.Popen(
        r"C:\Program Files\AccessData\FTK Imager\FTK Imager.exe",
        shell=True
    )

# ---------------- CUSTOM INSTRUCTION BOX ----------------
st.markdown(
    """
    <div class="instruction-box">
        <h4>Steps:</h4>
        <p>1. File → Capture Memory</p>
        <p>2. Save as .mem</p>
        <p>3. Use this dump in next page</p>
    </div>
    """,
    unsafe_allow_html=True
)

