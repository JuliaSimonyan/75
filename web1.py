import streamlit as st

st.set_page_config(page_title="Տվյալների Գրանցում", layout="centered")

# Դիզայնը՝ համապատասխանեցված «Խնդիրներ» էջի ոճին (մեղմ կանաչ, բեժ, կրեմ)
st.markdown("""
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
    .block-container { padding-top: 2rem !important; max-width: 1340px; }

    /* Վերին բեժ գոտի */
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

    /* Ձևի քարտ */
    [data-testid="stForm"] {
        background-color: var(--card);
        border: 1px solid var(--card-border);
        border-radius: 16px;
        padding: 32px 28px;
        box-shadow: 0 6px 18px rgba(42, 90, 64, 0.08);
    }
    h2 {
        text-align: center;
        color: var(--green-title) !important;
        font-size: 26px !important;
        font-weight: 800 !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 18px !important;
        padding-bottom: 12px !important;
        border-bottom: 2px solid var(--card-border);
    }
    label p {
        font-size: 13px !important;
        font-weight: 700 !important;
        color: var(--green-title) !important;
        text-transform: uppercase;
        letter-spacing: 0.4px;
    }

    /* Դաշտեր */
    [data-baseweb="input"], [data-baseweb="base-input"] {
        background-color: var(--input-bg) !important;
        border: 1px solid transparent !important;
        border-radius: 10px !important;
    }
    input {
        background-color: transparent !important;
        color: #1f2d24 !important;
        font-size: 15px !important;
    }
    input::placeholder { color: #8b93a5 !important; }
    [data-baseweb="input"]:focus-within {
        border-color: var(--green) !important;
        box-shadow: 0 0 0 3px rgba(42, 90, 64, 0.18) !important;
    }

    /* Կոճակ */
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

    /* Հաղորդագրություններ */
    .custom-success {
        margin-top: 16px; padding: 16px; border-radius: 12px;
        background-color: var(--blue-soft);
        border: 1px solid #aecbd9;
        color: var(--green-title);
        font-size: 15px; font-weight: 700; line-height: 1.5; text-align: center;
    }
    .custom-error {
        margin-top: 16px; padding: 14px; border-radius: 12px;
        background-color: var(--tan);
        border: 1px solid #c4b38f;
        color: #5a2d1f;
        font-size: 15px; font-weight: 700; text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="top-banner">'
    '<span class="brand">Մեր համայնքը՝ մեր ապագան</span>'
    '<span class="sub">Համայնքային նախաձեռնություններ և հաջողված պատմություններ</span>'
    '</div>',
    unsafe_allow_html=True,
)

with st.form("clear_form", clear_on_submit=True):
    st.markdown("<h2>Տվյալների Լրացում</h2>", unsafe_allow_html=True)

    login = st.text_input("Լոգին", placeholder="Մուտքագրեք լոգինը")
    login_password = st.text_input("Լոգինի գաղտնաբառ", type="password", placeholder="Մուտքագրեք լոգինի գաղտնաբառը")
    first_name = st.text_input("Անուն", placeholder="Մուտքագրեք անունը")
    last_name = st.text_input("Ազգանուն", placeholder="Մուտքագրեք ազգանունը")
    community = st.text_input("Համայնք", placeholder="Մուտքագրեք համայնքը")
    password = st.text_input("Գաղտնաբառ", type="password", placeholder="Ստեղծեք գաղտնաբառ")

    submitted = st.form_submit_button("Հաստատել")

if submitted:
    if not all([login.strip(), login_password, first_name.strip(), last_name.strip(), community.strip(), password]):
        st.markdown('<div class="custom-error">Խնդրում ենք լրացնել բոլոր դաշտերը։</div>', unsafe_allow_html=True)
    elif len(login_password) < 6 or len(password) < 6:
        st.markdown('<div class="custom-error">Գաղտնաբառերը պետք է լինեն առնվազն 6 նիշ։</div>', unsafe_allow_html=True)
    else:
        msg = (
            f"Գրանցված է՝ լոգին՝ {login.strip()}, {first_name.strip()} {last_name.strip()}, "
            f"համայնք՝ {community.strip()}։ Լոգինի գաղտնաբառը ({len(login_password)} նիշ) "
            f"և գաղտնաբառը ({len(password)} նիշ) պահպանված են։"
        )
        st.markdown(f'<div class="custom-success">{msg}</div>', unsafe_allow_html=True)
