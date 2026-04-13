import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Banking System", layout="centered")

# ---------- STYLE ----------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f172a, #020617);
    color: white;
}
.block-container {
    max-width: 450px;
    margin: auto;
}
.stButton>button {
    width: 100%;
    background: #2563eb;
    color: white;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

# ---------- SESSION ----------
if "page" not in st.session_state:
    st.session_state.page = "home"

# ---------- HOME ----------
if st.session_state.page == "home":
    st.title("🏦 Banking System")

    if st.button("Register User", key="home_user"):
        st.session_state.page = "register_user"

    if st.button("Register Admin", key="home_admin"):
        st.session_state.page = "register_admin"

    if st.button("Login", key="home_login"):
        st.session_state.page = "login"

# ---------- REGISTER USER ----------
elif st.session_state.page == "register_user":
    st.title("🧾 Register User")

    name = st.text_input("Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Register", key="reg_user_btn"):
        try:
            res = requests.post(f"{BASE_URL}/register", json={
                "name": name,
                "email": email,
                "password": password
            })

            data = res.json()

            if "error" in data:
                st.error(data["error"])
            else:
                st.success("User Registered ✅")
        except:
            st.error("Backend not running ❌")

    if st.button("⬅ Back", key="back_home1"):
        st.session_state.page = "home"

# ---------- REGISTER ADMIN ----------
elif st.session_state.page == "register_admin":
    st.title("🛠 Register Admin")

    name = st.text_input("Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Register Admin", key="reg_admin_btn"):
        try:
            res = requests.post(f"{BASE_URL}/register-admin", json={
                "name": name,
                "role": "admin",
                "email": email,
                "password": password
            })

            data = res.json()

            if "error" in data:
                st.error(data["error"])
            else:
                st.success(data["message"])
        except:
            st.error("Backend not running ❌")

    if st.button("⬅ Back", key="back_home2"):
        st.session_state.page = "home"

# ---------- LOGIN ----------
elif st.session_state.page == "login":
    st.title("🔐 Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login", key="login_btn"):
        try:
            res = requests.post(f"{BASE_URL}/login", json={
                "email": email,
                "password": password
            })

            data = res.json()

            if "role" in data:
                st.session_state.role = data["role"]
                st.session_state.user_id = data.get("user_id")
                st.session_state.page = "dashboard"
                st.rerun()
            else:
                st.error("Invalid credentials ❌")

        except Exception as e:
            st.error("Cannot connect to backend ❌")

    if st.button("⬅ Back", key="back_home3"):
        st.session_state.page = "home"

# ---------- DASHBOARD ----------
elif st.session_state.page == "dashboard":

    # ================= USER =================
    if st.session_state.role == "user":
        st.sidebar.title("👤 User Menu")

        option = st.sidebar.selectbox("Options", [
            "Balance", "Transfer", "History", "Logout"
        ])

        # BALANCE
        if option == "Balance":
            res = requests.get(f"{BASE_URL}/balance/{st.session_state.user_id}")
            data = res.json()

            st.success(f"💰 Balance: ₹{data['balance']}")
            st.write(f"🏦 Account ID: {int(data['account_id'])}")

            st.session_state.account_id = int(data["account_id"])

        # TRANSFER
        elif option == "Transfer":
            to = st.number_input("To Account", step=1)
            amt = st.number_input("Amount", step=1.0)

            if st.button("Send", key="send_btn"):
                res = requests.post(f"{BASE_URL}/transfer", json={
                    "from_account": st.session_state.account_id,
                    "to_account": int(to),
                    "amount": float(amt)
                })

                data = res.json()

                if "error" in data:
                    st.error(data["error"])
                else:
                    st.success(data["message"])

        # HISTORY
        elif option == "History":
            res = requests.get(f"{BASE_URL}/transactions/{st.session_state.account_id}")
            data = res.json()

            for tx in data:
                st.write(f"From {tx['from']} ➝ To {tx['to']} | ₹{tx['amount']}")

        # LOGOUT
        elif option == "Logout":
            st.session_state.clear()
            st.session_state.page = "home"
            st.rerun()

    # ================= ADMIN =================
    elif st.session_state.role == "admin":
        st.sidebar.title("🛠 Admin Menu")

        option = st.sidebar.selectbox("Options", [
            "Create Staff", "Logout"
        ])

        # CREATE STAFF
        if option == "Create Staff":
            st.title("👨‍💼 Create Staff")

            name = st.text_input("Name")
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")

            if st.button("Create", key="create_staff_btn"):
                res = requests.post(f"{BASE_URL}/create-staff", json={
                    "name": name,
                    "role": "staff",
                    "email": email,
                    "password": password
                })

                data = res.json()

                if "error" in data:
                    st.error(data["error"])
                else:
                    st.success(data["message"])

        # LOGOUT
        elif option == "Logout":
            st.session_state.clear()
            st.session_state.page = "home"
            st.rerun()