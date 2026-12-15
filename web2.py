import streamlit as st

st.set_page_config(page_title="Մաիլ Գաղտնաբառ", page_icon="✉️", layout="centered")

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Armenian:wght@400;500;700;800&display=swap');

        :root {
            --bg: #d9e5d6;
            --banner: #e6dfca;
            --card: #f4f1ea;
            --card-border: #e0dccf;
            --green: #2a5a40;
            --green-dark: #234b34;
            --green-title: #285239;
            --input-bg: #eef0f5;
            --blue-soft: #c9dfe9;
            --tan: #d7c8aa;
        }

        html, body, [class*="css"], .stApp, input, button, label, p {
            font-family: 'Noto Sans Armenian', sans-serif !important;
        }
        .stApp { background-color: var(--bg); }
        header[data-testid="stHeader"], #MainMenu, footer { display: none; }
        .block-container { padding-top: 2rem !important; max-width: 1560px; }

        .top-banner {
            background: var(--banner);
            border-bottom: 1px solid #d3caae;
            border-radius: 6px 6px 0 0;
            padding: 18px 24px;
            margin-bottom: 20px;
            display: flex; justify-content: space-between; align-items: center;
            gap: 12px; flex-wrap: wrap;
        }
        .top-banner .brand {
            color: var(--green-title);
            font-weight: 800; font-size: 18px;
            text-transform: uppercase; letter-spacing: 0.5px;
        }
        .top-banner .sub { color: #3b4a3f; font-size: 13px; font-weight: 500; }

        .page-title {
            text-align: center;
            color: var(--green-title);
            font-size: 28px; font-weight: 800;
            text-transform: uppercase; letter-spacing: 0.5px;
            border-bottom: 2px solid var(--card-border);
            padding-bottom: 10px; margin: 8px 0 18px;
        }

        [data-testid="stForm"] {
            background-color: var(--card);
            border: 1px solid var(--card-border);
            border-radius: 16px;
            padding: 28px 24px;
            box-shadow: 0 6px 18px rgba(42, 90, 64, 0.08);
        }

        [data-testid="stForm"] [data-testid="stWidgetLabel"] p {
            color: var(--green-title);
            font-size: 13px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.4px;
        }

        [data-testid="stForm"] [data-baseweb="input"],
        [data-testid="stForm"] [data-baseweb="base-input"] {
            background-color: var(--input-bg) !important;
            border: 1px solid transparent !important;
            border-radius: 10px !important;
        }
        [data-testid="stForm"] input {
            background-color: transparent !important;
            color: #1f2d24 !important;
            font-size: 15px !important;
        }
        [data-testid="stForm"] input::placeholder { color: #8b93a5 !important; }
        [data-testid="stForm"] [data-baseweb="input"]:focus-within {
            border-color: var(--green) !important;
            box-shadow: 0 0 0 3px rgba(42, 90, 64, 0.18) !important;
        }

        [data-testid="stFormSubmitButton"] button {
            background-color: var(--green) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 8px !important;
            padding: 10px 28px !important;
            font-weight: 700 !important;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            width: 100%;
            transition: background-color .2s;
        }
        [data-testid="stFormSubmitButton"] button:hover {
            background-color: var(--green-dark) !important;
            color: #ffffff !important;
        }

        /* st.success / st.error՝ նույն գունային ընտանիքում */
        [data-testid="stAlert"] {
            border-radius: 12px;
            border: 1px solid #c4b38f;
            background-color: var(--tan);
            color: #3a2a1a;
        }
        [data-testid="stAlert"] p { font-weight: 700; }
        [data-testid="stAlertContentSuccess"] { color: var(--green-title); }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="top-banner">'
    '<span class="brand">Մեր համայնքը՝ մեր ապագան</span>'
    '<span class="sub">Համայնքային նախաձեռնություններ և հաջողված պատմություններ</span>'
    '</div>',
    unsafe_allow_html=True,
)

st.markdown('<div class="page-title">Մուտք Գործել</div>', unsafe_allow_html=True)

with st.form("mail_password_form", clear_on_submit=True):
    mail = st.text_input("Էլ․ հասցե", placeholder="Մուտքագրեք Էլ․ հասցեն")
    password = st.text_input("Գաղտնաբառ", type="password", placeholder="Մուտքագրեք գաղտնաբառը")
    submitted = st.form_submit_button("Հաստատել")

if submitted:
    clean_mail = mail.strip()
    if not clean_mail or "@" not in clean_mail or "." not in clean_mail.split("@")[-1]:
        st.error("Խնդրում ենք մուտքագրել վավեր մաիլի հասցե։")
    elif len(password) < 6:
        st.error("Գաղտնաբառը պետք է լինի առնվազն 6 նիշ։")
    else:
        st.success(f"Մուտքագրված է՝ մաիլ՝ {clean_mail}, գաղտնաբառ՝ {len(password)} նիշ։")
