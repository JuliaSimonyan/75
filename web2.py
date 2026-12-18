
import streamlit as st
import json
import hashlib
import hmac
from pathlib import Path



BASE_DIR = Path(__file__).resolve().parent.parent
USERS_FILE = BASE_DIR / "users.json"


def load_users():
    if not USERS_FILE.exists():
        return []

    try:
        with open(USERS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def check_password(password, salt, saved_hash):

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        600000
    ).hex()

    return hmac.compare_digest(
        password_hash,
        saved_hash
    )


# =====================================================
# ORIGINAL DESIGN + DARK MODE
# =====================================================

st.html("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Armenian:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #e5ebdf;
    --banner: #e9e1ce;
    --card: #f8f6ef;
    --card-border: #d9dfd2;
    --green: #2a5a40;
    --green-dark: #234b34;
    --green-title: #285239;
    --input-bg: #edf1eb;
    --text: #25372b;
}

html, body, [class*="css"], .stApp,
input, textarea, button, label {
    font-family: 'Noto Sans Armenian', sans-serif !important;
}

.stApp {
    background: var(--bg);
    color: var(--text);
}

header[data-testid="stHeader"],
#MainMenu,
footer {
    display: none;
}

.block-container {
    max-width: 1260px !important;
    padding: 2rem 5% 3rem 5% !important;
}

h1, h2, h3 {
    color: var(--green-title) !important;
    font-weight: 800 !important;
}

p {
    color: var(--text);
    line-height: 1.8;
}

[data-testid="stForm"] {
    background: var(--card);
    border: 1px solid var(--card-border);
    border-radius: 20px;
    padding: 30px;
    box-shadow: 0 7px 22px rgba(42,90,64,.07);
}

label p {
    color: var(--green-title) !important;
    font-size: 14px !important;
    font-weight: 700 !important;
}

[data-baseweb="input"],
[data-baseweb="base-input"] {
    background: var(--input-bg) !important;
    border: 1px solid var(--card-border) !important;
    border-radius: 12px !important;
}

input {
    color: var(--text) !important;
}

[data-baseweb="input"]:focus-within {
    border-color: var(--green) !important;
    box-shadow: 0 0 0 3px rgba(42,90,64,.13) !important;
}

[data-testid="stFormSubmitButton"] button,
div.stButton > button {
    background: var(--green) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 12px 25px !important;
    font-weight: 700 !important;
}

[data-testid="stFormSubmitButton"] button:hover,
div.stButton > button:hover {
    background: var(--green-dark) !important;
}

[data-testid="stAlert"] {
    border-radius: 12px;
}

.auth-banner {
    background: var(--banner);
    border: 1px solid var(--card-border);
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 25px;
    text-align: center;
}

.auth-banner h2 {
    margin: 0;
    color: var(--green-title);
}

/* DARK MODE */

@media (prefers-color-scheme: dark) {
    :root {
        --bg: #151e19;
        --banner: #26352c;
        --card: #202c24;
        --card-border: #3a4b3e;
        --green: #4d8b65;
        --green-dark: #3d7453;
        --green-title: #a9d2b1;
        --input-bg: #18231d;
        --text: #e4eee6;
    }

    .stApp {
        background: var(--bg);
        color: var(--text);
    }

    p, label, small {
        color: var(--text);
    }

    input {
        color: var(--text) !important;
        background: var(--input-bg) !important;
        -webkit-text-fill-color: var(--text) !important;
    }

    [data-testid="stForm"] {
        box-shadow: 0 7px 22px rgba(0,0,0,.2);
    }

    [data-baseweb="input"],
    [data-baseweb="base-input"] {
        background: var(--input-bg) !important;
        border-color: var(--card-border) !important;
    }
}

@media (max-width: 768px) {
    .block-container {
        padding: 1rem 4% 2rem 4% !important;
    }

    [data-testid="stForm"] {
        padding: 18px;
    }
}

</style>
""")

# =====================================================
# LOGIN HEADER
# =====================================================

st.html("""
<div class="auth-banner">
    <h2>Մեր համայնքը՝ մեր ապագան</h2>
    <p>Բարի վերադարձ մեր համայնք։</p>
</div>
""")

st.title("Մուտք գործել")

# =====================================================
# ALREADY LOGGED IN
# =====================================================

if st.session_state.get("logged_in"):

    user = st.session_state["user"]

    st.success(
        f"Բարի գալուստ, {user['first_name']} {user['last_name']}։"
    )

    st.write(f"**Մուտքանուն:** {user['login']}")
    st.write(f"**Համայնք:** {user['community']}")

    if st.button("Դուրս գալ"):
        st.session_state.pop("logged_in", None)
        st.session_state.pop("user", None)
        st.rerun()

else:

    # =================================================
    # LOGIN FORM
    # =================================================

    with st.form("login_form"):

        login = st.text_input(
            "Մուտքանուն",
            placeholder="Մուտքագրեք ձեր մուտքանունը"
        )

        password = st.text_input(
            "Գաղտնաբառ",
            type="password"
        )

        submitted = st.form_submit_button(
            "Մուտք գործել",
            use_container_width=True
        )

    # =================================================
    # LOGIN VALIDATION
    # =================================================

    if submitted:

        login = login.strip().lower()

        if not login or not password:
            st.error("Խնդրում ենք լրացնել բոլոր դաշտերը։")

        else:
            users = load_users()

            user = next(
                (
                    item for item in users
                    if item.get("login") == login
                ),
                None
            )

            if user and check_password(
                password,
                user["salt"],
                user["password_hash"]
            ):

                st.session_state["logged_in"] = True

                st.session_state["user"] = {
                    "login": user["login"],
                    "first_name": user["first_name"],
                    "last_name": user["last_name"],
                    "community": user["community"]
                }

                st.success(
                    f"Բարի գալուստ, {user['first_name']}։"
                )

                st.rerun()

            else:
                st.error("Մուտքանունը կամ գաղտնաբառը սխալ է։")

