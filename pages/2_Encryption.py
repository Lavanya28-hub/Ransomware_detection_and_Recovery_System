import streamlit as st
import os 
import base64
import secrets 
import string 
import tkinter as tk 
from tkinter import filedialog 
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
st.set_page_config(page_title="Encryption", layout="centered") 
# ============================== # BACKGROUND + THEME
# ============================== 
def set_encryption_background(image_file):
    with open(image_file, "rb") as img:
        encoded = base64.b64encode(img.read()).decode() 
    st.markdown(f""" 
    <style>
    .stApp {{ 
        background-image: url("data:image/png;base64,{encoded}"); 	
        background-size: cover; 
        background-position: center;
        background-attachment: fixed; 
        background-repeat: no-repeat; 
    }} 
    .stApp::before {{
        content: "";
        position: fixed; 
        inset: 0; 
        background: rgba(0,0,0,0.75); 
        z-index: -1; 
    }} 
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
    h1 {{
        text-align: center; 
        color: #00ffff;
        text-shadow: 0 0 15px #00ffff;
    }} 
    div.stButton {{
        display: flex;
        justify-content: center;
        align-items: center;
        width: 100%;
            /* center horizontally */
    }}

    .stButton button {{
        background: linear-gradient(135deg,#00c6ff,#0072ff);
        color: white !important;
        border-radius: 12px;
        padding: 14px 20px;
        font-weight: 600;
        border: none;

        width: 320px;              /* fixed same width */
        height: 55px;              /* fixed same height */

        display: flex;
        align-items: center;
        justify-content: center;

        margin: 12px auto;
        font-size: 16px;

        box-shadow: 0 0 18px #00c6ff;
        transition: all 0.3s ease;
    }}

    .stButton button:hover {{
        transform: scale(1.05);
        box-shadow: 0 0 28px #00ffff;
    }}
    section[data-testid="stSidebar"] {{ 
        background: linear-gradient(180deg,#0f172a,#020617) !important;
    }} 
    section[data-testid="stSidebar"] * {{
        color: #f0fafa !important; 
    }} 
    header[data-testid="stHeader"] {{
    background: transparent;
    }}
    </style> 
    """, unsafe_allow_html=True)
set_encryption_background("images/hacker1.png") 

# ============================== # AES KEY GENERATION # ============================== 
def generate_random_key(): 
    prefix = b"FORENSIC_KEY_"
    random_digits = ''.join(secrets.choice(string.digits) for _ in range(19)).encode()
    return prefix + random_digits 
# EXACTLY 32 bytes # ==============================
#  # FOLDER PICKER # ============================== 
def select_folder():
    root = tk.Tk() 
    root.withdraw() 
    root.attributes('-topmost', True) 
    folder = filedialog.askdirectory() 
    root.destroy() 
    return folder 
# ============================== # ENCRYPT FOLDER # ============================== 
def encrypt_folder(folder_path, key):
    encrypted_files = 0 
    for root_dir, dirs, files in os.walk(folder_path): 
        for filename in files: # Skip already encrypted files 
            if filename.endswith(".enc"): 
                continue 
            filepath = os.path.join(root_dir, filename) 

            try:
                with open(filepath, "rb") as f:
                    data = f.read() 
                    iv = os.urandom(16)
                    cipher = AES.new(key, AES.MODE_CBC, iv)
                    encrypted = cipher.encrypt(pad(data, AES.block_size)) 
                    encrypted_path = filepath + ".enc"
                with open(encrypted_path, "wb") as f:
                    f.write(iv + encrypted)
                os.remove(filepath) # delete original
                encrypted_files += 1 
            except: 
                continue 
    return encrypted_files

# ============================== # UI # ============================== 
st.title("🔐 Folder Encryption ")


if st.button("📂 Select Target Folder  "):
    folder_path = select_folder()
    if folder_path:
        st.session_state["folder_path"] = folder_path
        st.success(f"Selected Folder: {folder_path}")

if st.button("🔐 Encrypt Selected Folder"):
    if "folder_path" not in st.session_state:
        st.warning("Please select a folder first.")
    else:
        import time

        start_time = time.time()
        key = generate_random_key()
        folder_path = st.session_state["folder_path"]
        count = encrypt_folder(folder_path, key)
        end_time = time.time()
        encryption_time = round(end_time - start_time, 2)
        st.success("✅ Encryption completed successfully")

        
        aes_key = key.decode("utf-8")
        progress = st.progress(0)
        files = len(os.listdir(folder_path))

        for i, file in enumerate(os.listdir(folder_path)):
            progress.progress((i+1)/files)
        st.markdown(f"""

        <div style="display:grid; grid-template-columns:1fr 1fr; gap:20px; margin-top:20px;">

        <div style="background:linear-gradient(135deg,#0f172a,#020617);
        padding:20px;border-radius:15px;
        border:1px solid #00ffff;
        box-shadow:0 0 15px rgba(0,255,255,0.3);
        color:#00ffff;text-align:center;">

        <h4>🔐 Encryption Status</h4>
        <p style="font-size:20px;font-weight:700;">Completed</p>

        </div>

        <div style="background:linear-gradient(135deg,#0f172a,#020617);
        padding:20px;border-radius:15px;
        border:1px solid #00ffff;
        box-shadow:0 0 15px rgba(0,255,255,0.3);
        color:#00ffff;text-align:center;">

        <h4>📁 Files Encrypted</h4>
        <p style="font-size:36px;font-weight:700;">{count}</p>

        </div>

        <div style="background:linear-gradient(135deg,#0f172a,#020617);
        padding:20px;border-radius:15px;
        border:1px solid #00ffff;
        box-shadow:0 0 15px rgba(0,255,255,0.3);
        color:#00ffff;text-align:center;">

        <h4>🔑 AES-256 Key</h4>
        <p style="font-size:16px;font-weight:600;word-break:break-all;">{aes_key}</p>

        </div>

        <div style="background:linear-gradient(135deg,#0f172a,#020617);
        padding:20px;border-radius:15px;
        border:1px solid #00ffff;
        box-shadow:0 0 15px rgba(0,255,255,0.3);
        color:#00ffff;text-align:center;">

        <h4>⏱ Encryption Time</h4>
        <p style="font-size:20px;font-weight:700;">{encryption_time} sec</p>

        </div>

        </div>

        <div style="margin-top:25px;
        background:linear-gradient(135deg,#3b1f1f,#7f1d1d);
        padding:20px;border-radius:15px;
        border:1px solid #ff4d4d;
        color:#ff8080;
        font-size:18px;
        font-weight:700;
        text-align:center;
        box-shadow:0 0 15px rgba(255,0,0,0.4);">

        ⚠ Your files are locked

        </div>

        """, unsafe_allow_html=True)