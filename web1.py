import streamlit as st
import json
import hashlib
import secrets
from pathlib import Path

# Save users.json in the main project folder
USERS_FILE = Path(__file__).resolve().parent.parent / "users.json"


def load_users():
    if not USERS_FILE.exists():
        return []

    try:
        with open(USERS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_users(users):
    with open(USERS_FILE, "w", encoding="utf-8") as file:
        json.dump(users, file, ensure_ascii=False, indent=4)


def hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_hex(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        600000
    ).hex()

    return salt, hashed


# PAGE DESIGN
st.set_page_config(
    page_title="Գրանցում",
    page_icon="🏡",
    layout="centered"
)

st.title("🏡 Ստեղծել հաշիվ")
st.write("Միացե՛ք մեր համայնքին՝ մեր ապագայի համար։")

st.divider()

with st.form("registration_form"):

    username = st.text_input("Մուտքանուն")

    first_name = st.text_input("Անուն")

    last_name = st.text_input("Ազգանուն")

    community = st.text_input("Համայնք")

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


if submitted:

    username = username.strip().lower()
    first_name = first_name.strip()
    last_name = last_name.strip()
    community = community.strip()

    if not all([
        username,
        first_name,
        last_name,
        community,
        password,
        confirm_password
    ]):
        st.error("Խնդրում ենք լրացնել բոլոր դաշտերը։")

    elif len(username) < 3:
        st.error("Մուտքանունը պետք է ունենա առնվազն 3 նիշ։")

    elif len(password) < 8:
        st.error("Գաղտնաբառը պետք է ունենա առնվազն 8 նիշ։")

    elif password != confirm_password:
        st.error("Գաղտնաբառերը չեն համընկնում։")

    else:
        users = load_users()

        existing_user = any(
            user["username"] == username
            for user in users
        )

        if existing_user:
            st.error("Այս մուտքանունն արդեն օգտագործվում է։")

        else:
            salt, password_hash = hash_password(password)

            new_user = {
                "username": username,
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


st.divider()

st.write("Արդեն ունե՞ք հաշիվ։")

st.page_link(
    "pages/2_Login.py",
    label="Մուտք գործել"
)
