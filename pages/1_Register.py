import streamlit as st
from blockchain_logger import register_user, is_user_registered, get_user_details
import base64

def registration(image_file):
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
    header[data-testid="stHeader"] {{
    background: transparent;
    }}

</style>
    """, unsafe_allow_html=True)
registration("images/home.png")
st.title("🔐 Blockchain Registration")


# ---------------------------------------------------------
# 🔎 CHECK IF ALREADY REGISTERED
# ---------------------------------------------------------

if is_user_registered():

    st.success("✅ Wallet is already registered on the blockchain.")

    details = get_user_details()

    st.subheader("👤 Registered User Details")
    st.write("**Name:**", details[0])
    st.write("**Email:**", details[1])
    st.write("**Organization:**", details[2])

    st.stop()  # Stop page if already registered


# ---------------------------------------------------------
# 📝 REGISTRATION FORM
# ---------------------------------------------------------

with st.form("registration_form"):

    name = st.text_input("Full Name")
    email = st.text_input("Email Address")
    organization = st.text_input("Organization")

    submitted = st.form_submit_button("Register on Blockchain")

    if submitted:

        # Basic Validation
        if not name.strip() or not email.strip() or not organization.strip():
            st.warning("⚠️ Please fill all fields.")
        else:
            try:
                tx_hash = register_user(name, email, organization)

                st.success("✅ Registered Successfully!")
                st.write("### 🔗 Transaction Details")
                st.write("Transaction Hash:", tx_hash)

                # Fetch and display stored blockchain data
                details = get_user_details()

                st.subheader("👤 Stored On-Chain Data")
                st.write("**Name:**", details[0])
                st.write("**Email:**", details[1])
                st.write("**Organization:**", details[2])

            except Exception as e:
                st.error(f"❌ Registration Failed: {e}")