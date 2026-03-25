import streamlit as st
import zipfile
import os
import shutil
from pathlib import Path
from io import BytesIO

from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import base64

def set_decryption_background(image_file):
    with open(image_file, "rb") as img:
        encoded = base64.b64encode(img.read()).decode()

    st.markdown(f"""
    <style>

    /* ===============================
       MAIN BACKGROUND
    =============================== */
    .stApp {{
        background-image: url("data:image/png;base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    .stApp::before {{
        content: "";
        position: fixed;
        inset: 0;
        background: rgba(0, 0, 0, 0.75);
        z-index: -1;
    }}

    /* HEADINGS */
    h1, h2, h3, h4 {{
        color: #ffffff !important;
        font-weight: 700 !important;
        text-shadow: 0 0 10px rgba(0,150,255,0.8);
    }}

    /* TEXT */
    p, label, span, div {{
        color: #e2e8f0 !important;
        font-weight: 500;
    }}

    /* SIDEBAR */
    section[data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #0f172a, #020617) !important;
        color: #f0fafa !important;
        border-right: 2px solid #1e293b;
    }}

    section[data-testid="stSidebar"] * {{
        color: #f0fafa !important;
    }}

    /* Glass Container */
    .block-container {{
        background: rgba(15,23,42,0.75);
        padding: 2.5rem 3rem;
        border-radius: 20px;
        backdrop-filter: blur(12px);
        box-shadow: 0 0 40px rgba(0,255,255,0.2);
        max-width: 750px;
        margin-top: 4rem;
        border: 1px solid rgba(0,255,255,0.2);
    }}

    /* Buttons */
    .stButton>button {{
        background: linear-gradient(90deg, #00c6ff, #0072ff);
        color: white !important;
        border: none;
        border-radius: 10px;
        padding: 8px 16px;
        font-weight: 600;
        box-shadow: 0 0 15px #00c6ff;
        transition: 0.3s ease;
    }}

    .stButton>button:hover {{
        transform: scale(1.05);
        box-shadow: 0 0 25px #00ffff;
    }}

    /* Download Button */
    div.stDownloadButton > button {{
        background: linear-gradient(90deg, #00c6ff, #0072ff);
        color: white !important;
        border-radius: 12px;
        padding: 10px 20px;
        font-weight: 600;
        border: none;
        width: 100%;
        box-shadow: 0 0 20px #00c6ff;
        transition: 0.3s ease;
    }}

    div.stDownloadButton > button:hover {{
        transform: scale(1.05);
        box-shadow: 0 0 30px #00ffff;
    }}
    /* Drag and Drop text */
    div[data-testid="stFileUploader"] span {{
        color: #5999f0 !important;
        font-weight: 600 !important;
    }}

    /* Header remove white bar */
    header[data-testid="stHeader"] {{
        background: transparent;
    }}

    </style>
    """, unsafe_allow_html=True)
set_decryption_background("images/decryption.png")

# ---------------- Config ----------------
EXTRACT_DIR = "extracted_data"
DECRYPTED_DIR = "decrypted_data"


st.title("🔓 AES Key Detection & Folder Decryption")

zip_file = st.file_uploader("📦 Upload Encrypted ZIP", type="zip")
key_file = st.file_uploader("🔑 Upload keys.txt", type="txt")


# ---------------- Helpers ----------------

def extract_zip(zipf):
    for d in [EXTRACT_DIR, DECRYPTED_DIR]:
        if os.path.exists(d):
            shutil.rmtree(d)
        os.mkdir(d)

    with zipfile.ZipFile(zipf) as z:
        z.extractall(EXTRACT_DIR)


def decrypt_with_key(enc_file, key):
    with open(enc_file, "rb") as f:
        iv = f.read(16)
        ciphertext = f.read()

    cipher = AES.new(key, AES.MODE_CBC, iv)
    plaintext = cipher.decrypt(ciphertext)

    # Padding validation = correct key detection
    return unpad(plaintext, AES.block_size)


def load_keys(key_file):
    raw = key_file.read()

    if isinstance(raw, str):
        raw = raw.encode()

    keys = []
    for line in raw.splitlines():
        k = line.strip()

        if (
            len(k) == 32 and
            k.startswith(b"FORENSIC_KEY_") and
            k[13:].decode(errors="ignore").isdigit()
        ):
            keys.append(k)

    return keys


def zip_folder(folder_path):
    buffer = BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(folder_path):
            for file in files:
                full_path = os.path.join(root, file)
                relative_path = os.path.relpath(full_path, folder_path)
                z.write(full_path, relative_path)

    buffer.seek(0)
    return buffer


# ---------------- Main Logic ----------------

if st.button("🚀 Detect Key & Decrypt"):

    if not zip_file or not key_file:
        st.warning("Please upload both encrypted ZIP and keys file.")
        st.stop()

    extract_zip(zip_file)

    encrypted_files = list(Path(EXTRACT_DIR).rglob("*.enc"))

    if not encrypted_files:
        st.error("No .enc files found in ZIP.")
        st.stop()

    keys = load_keys(key_file)

    if not keys:
        st.error("No valid AES keys found in uploaded file.")
        st.stop()

    st.info(f"Loaded {len(keys)} key candidates. Trying each key...")

    found_key = None

    # 🔍 Try each key using padding validation
    for key in keys:
        try:
            decrypt_with_key(encrypted_files[0], key)
            found_key = key
            break
        except:
            continue

    if not found_key:
        st.error("❌ No valid AES key detected.")
        st.stop()

    # ✅ Key found
    st.success("✅ Valid AES Key Detected")
    st.markdown(f"""
<div style="
    background: linear-gradient(90deg,#020617,#0f172a);
    padding:15px;
    border-radius:12px;
    border:1px solid rgba(0,255,255,0.4);
    box-shadow:0 0 15px rgba(0,255,255,0.3);
    margin-top:10px;
">
    <span style="
        color:#00ffff;
        font-weight:700;
        font-size:16px;
        letter-spacing:1px;
    ">
    {found_key.decode()}
    </span>
</div>
""", unsafe_allow_html=True)

    # 🔓 Decrypt all files
    for enc_file in encrypted_files:
        try:
            plaintext = decrypt_with_key(enc_file, found_key)

            output_path = Path(DECRYPTED_DIR) / enc_file.relative_to(EXTRACT_DIR)
            output_path = output_path.with_suffix("")

            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_bytes(plaintext)

        except:
            continue

    st.success("🎉 Folder decrypted successfully!")

    # 📦 Prepare ZIP download
    decrypted_zip = zip_folder(DECRYPTED_DIR)

    st.download_button(
        label="⬇️ Download Decrypted Folder",
        data=decrypted_zip,
        file_name="decrypted_folder.zip",
        mime="application/zip"
    )