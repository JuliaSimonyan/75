
import streamlit as st
import json
import hashlib
import secrets
from pathlib import Path
import os

# =====================================================
# USER DATA
# =====================================================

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


def save_users(users):
    temp_file = USERS_FILE.with_suffix(".tmp")

    with open(temp_file, "w", encoding="utf-8") as file:
        json.dump(users, file, ensure_ascii=False, indent=4)
        file.flush()
        os.fsync(file.fileno())

    os.replace(temp_file, USERS_FILE)


def hash_password(password):
    salt = secrets.token_bytes(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        600000
    )

    return salt.hex(), password_hash.hex()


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
    --blue-soft: #d4e5eb;
    --input-bg: #edf1eb;
    --text: #25372b;
    --muted: #526052;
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
        --blue-soft: #263b40;
        --input-bg: #18231d;
        --text: #e4eee6;
        --muted: #b5c5b8;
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
# REGISTRATION HEADER
# =====================================================

st.html("""
<div class="auth-banner">
    <h2>Մեր համայնքը՝ մեր ապագան</h2>
    <p>Միացե՛ք մեր համայնքին։</p>
</div>
""")

st.title("Ստեղծել հաշիվ")

# =====================================================
# REGISTRATION FORM
# =====================================================

with st.form("registration_form"):

    login = st.text_input(
        "Մուտքանուն",
        placeholder="Մուտքագրեք ձեր մուտքանունը"
    )

    first_name = st.text_input(
        "Անուն",
        placeholder="Մուտքագրեք ձեր անունը"
    )

    last_name = st.text_input(
        "Ազգանուն",
        placeholder="Մուտքագրեք ձեր ազգանունը"
    )

    community = st.text_input(
        "Համայնք",
        placeholder="Մուտքագրեք ձեր համայնքը"
    )

    password = st.text_input(
        "Գաղտնաբառ",
        type="password"
    )

    confirm_password = st.text_input(
        "Կրկնել գաղտնաբառը",
        type="password"
    )

    submitted = st.form_submit_button(
        "Գրանցվել",
        use_container_width=True
    )

# =====================================================
# REGISTRATION VALIDATION
# =====================================================

if submitted:

    login = login.strip().lower()
    first_name = first_name.strip()
    last_name = last_name.strip()
    community = community.strip()

    if not all([
        login,
        first_name,
        last_name,
        community,
        password,
        confirm_password
    ]):
        st.error("Խնդրում ենք լրացնել բոլոր դաշտերը։")

    elif len(login) < 3:
        st.error("Մուտքանունը պետք է ունենա առնվազն 3 նիշ։")

    elif len(password) < 8:
        st.error("Գաղտնաբառը պետք է ունենա առնվազն 8 նիշ։")

    elif password != confirm_password:
        st.error("Գաղտնաբառերը չեն համընկնում։")

    else:
        users = load_users()

        existing_user = any(
            user.get("login") == login
            for user in users
        )

        if existing_user:
            st.error("Այս մուտքանունն արդեն գրանցված է։")

        else:
            salt, password_hash = hash_password(password)

            new_user = {
                "login": login,
                "first_name": first_name,
                "last_name": last_name,
                "community": community,
                "salt": salt,
                "password_hash": password_hash
            }

            users.append(new_user)

            try:
                save_users(users)

                st.success("Գրանցումը հաջողությամբ կատարվեց։")
                st.info("Այժմ կարող եք մուտք գործել։")

                st.page_link(
                    "pages/2_Login.py",
                    label="Մուտք գործել"
                )

            except OSError:
                st.error("Տվյալները պահպանել չհաջողվեց։")


