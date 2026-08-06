import streamlit as st
import base64

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Ransomware Detection Framework",
    layout="wide"
)

# ---------------- BACKGROUND ----------------
def set_bg(image_file):
    with open(image_file, "rb") as f:
        data = base64.b64encode(f.read()).decode()
    st.markdown(f"""
    <style>

    /* GOOGLE FONT */
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Orbitron', sans-serif;
    }}

    /* APP BACKGROUND */
    .stApp {{
        background-image: url("data:image/png;base64,{data}");
        background-size: cover;
        background-attachment: fixed;
    }}

    /* DARK OVERLAY */
    .stApp::before {{
        content: "";
        position: fixed;
        inset: 0;
        background: rgba(0,0,0,0.80);
        z-index: -1;
    }}

    /* MAIN CONTAINER */
    .block-container {{
        background: rgba(0,0,0,0.65);
        padding: 40px;
        border-radius: 15px;
    }}

    

    /* HEADINGS */
    h1 {{
        font-size: 42px;
        font-weight: 800;
        background: linear-gradient(90deg,#00e5ff,#00ffcc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}

    h2,h3,h4 {{
        color: #00e5ff !important;
    }}

    /* TEXT VISIBILITY */
    p, span, label, div {{
        color: #e2e8f0 !important;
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
        header[data-testid="stHeader"] {{
        background: transparent;
        }}
    </style>
    """, unsafe_allow_html=True)

set_bg("images/home.png")
st.markdown("""
<style>

/* FIXED TOP RIGHT BRAND (NO OVERLAP) */
.top-brand {
    position: fixed;
    top: 12px;
    right: 120px;  /* moved left to avoid Deploy button */
    font-size: 20px;
    font-weight: 800;
    background: linear-gradient(90deg,#00e5ff,#00ff9f);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    z-index: 999;
}

/* OPTIONAL: RESPONSIVE ADJUSTMENT */
@media (max-width: 768px) {
    .top-brand {
        right: 90px;
        font-size: 16px;
    }
}

header[data-testid="stHeader"] {
    background: transparent;
}

</style>

<div class="top-brand">🛡️ RansomShield</div>
""", unsafe_allow_html=True)

# ---------------- HERO ----------------
st.markdown("""
<div style="text-align:center; padding:50px;">
    <h1>A Blockchain Assisted Machine Learning Approach for Ransomware Detection and Forensic Recovery</h1>
    <p style="font-size:20px;">
        Real-time Detection • Memory Forensics • Secure Recovery • Blockchain Logging
    </p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ---------------- CYBER STATS ----------------
st.subheader("📊 Cyber Threat Statistics (India)")

col1, col2, col3, col4 = st.columns(4)

def stat(title, value):
    st.markdown(f"""
    <div style="background:rgba(0,20,40,0.9);
    padding:20px;border-radius:15px;text-align:center;
    border:1px solid rgba(0,255,255,0.3);">
    <h4>{title}</h4>
    <h2 style="color:#00ffff;">{value}</h2>
    </div>
    """, unsafe_allow_html=True)

with col1:
    stat("Total Cyber Crimes", "15+ Lakhs")

with col2:
    stat("Ransomware Attacks", "50,000+")

with col3:
    stat("Daily Attacks", "3,000+")

with col4:
    stat("Growth Rate", "↑ 30%")

st.divider()

# ---------------- WORKFLOW ----------------
st.subheader("🔄 Detection & Recovery Pipeline")

st.markdown("""
<style>
.flow {display:flex;justify-content:space-between;align-items:center;}
.step {
background:linear-gradient(145deg,#020617,#0f172a);
padding:20px;border-radius:15px;width:180px;text-align:center;
border:1px solid rgba(0,255,255,0.3);transition:0.3s;
}
.step:hover {
transform:translateY(-8px);
box-shadow:0 0 20px cyan;
}
.arrow {font-size:28px;color:#00ffff;}
</style>

<div class="flow">

<div class="step">📂<h4>Upload</h4><p>Input file</p></div>
<div class="arrow"></div>

<div class="step">🤖<h4>ML Detect</h4><p>Classify threat</p></div>
<div class="arrow"></div>

<div class="step">🧠<h4>Memory Scan</h4><p>Analyze RAM</p></div>
<div class="arrow"></div>

<div class="step">🔑<h4>Key Recovery</h4><p>Extract keys</p></div>
<div class="arrow"></div>

<div class="step">⛓️<h4>Blockchain</h4><p>Secure logs</p></div>

</div>
""", unsafe_allow_html=True)

st.divider()

# ---------------- THREAT DASHBOARD ----------------
st.subheader("📈 Real-Time Threat Intelligence")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("Threats Detected", "249", "+12 today")

with c2:
    st.metric("Files Scanned", "1,844", "+85 today")

with c3:
    st.metric("Response Time", "<45 ms")

st.progress(70, text="System Security Level")

st.divider()

# ---------------- FEATURES ----------------
st.subheader("🛡️ Security Modules")

cols = st.columns(3)

features = [
    ("🤖 ML Detection", "Detect ransomware patterns"),
    ("🧠 Memory Forensics", "Analyze live RAM"),
    ("🔑 Key Extraction", "Recover encryption keys"),
    ("🔓 File Decryption", "Restore files"),
    ("⛓ Blockchain Logs", "Tamper-proof storage"),
    ("📊 Threat Dashboard", "Analytics view")
]

for i, (title, desc) in enumerate(features):
    with cols[i % 3]:
        st.markdown(f"""
        <div style="background:rgba(0,20,40,0.9);
        padding:20px;border-radius:15px;margin:10px 0;
        border:1px solid rgba(0,255,255,0.3);">
        <h4>{title}</h4>
        <p>{desc}</p>
        </div>
        """, unsafe_allow_html=True)

st.divider()

# ---------------- FOOTER ----------------
st.caption("© 2026 | AI-Based Ransomware Detection & Recovery System")