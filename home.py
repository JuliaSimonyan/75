
import streamlit as st
from pathlib import Path

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Մեր համայնքը՝ մեր ապագան",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =====================================================
# IMAGE FOLDER
# =====================================================

BASE_DIR = Path(__file__).parent
IMAGE_DIR = BASE_DIR
IMAGE_DIR.mkdir(exist_ok=True)

def show_image(filename, caption="", height=None):
    """
    Displays an image from the local images folder.
    If the image does not exist, displays a placeholder.
    """
    image_path = IMAGE_DIR / filename

    if image_path.exists():
        st.image(
            str(image_path),
            caption=caption if caption else None,
            use_container_width=True
        )
    else:
        st.html(
            f"""
            <div class="image-placeholder"
                 style="height:{height or 210}px;">
                <div>
                    <span style="font-size:35px;"></span>
                    <p>{filename}</p>
                    <small>Ավելացրու նկարը images թղթապանակում</small>
                </div>
            </div>
            """
        )


# =====================================================
# CUSTOM CSS
# =====================================================

st.html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Armenian:wght@400;500;600;700;800&display=swap');

/* Theme tokens: light by default */
:root {
    color-scheme: light dark;
    --page-bg: #e9eee6;
    --surface: #fbfaf5;
    --surface-alt: #e8efe7;
    --banner-bg: #eee7d7;
    --border: #d5dfd2;
    --text: #26372d;
    --muted: #58685d;
    --heading: #285239;
    --green: #2a5a40;
    --green-hover: #214832;
    --input-bg: #ffffff;
    --input-text: #26372d;
    --placeholder: #748277;
    --metric-bg: #e0edf0;
    --metric-border: #c7dce0;
    --shadow: 0 5px 18px rgba(27, 55, 37, .07);
    --focus: rgba(42, 90, 64, .20);
}

/* Streamlit dark theme */
html[data-theme="dark"],
html[data-theme="dark"] body {
    color-scheme: dark;
}
html[data-theme="dark"] {
    --page-bg: #151d19;
    --surface: #202b25;
    --surface-alt: #26362d;
    --banner-bg: #29362d;
    --border: #3b5043;
    --text: #e8efe9;
    --muted: #b4c2b7;
    --heading: #b8d9c0;
    --green: #79b68d;
    --green-hover: #91c9a2;
    --input-bg: #18231d;
    --input-text: #f0f5f1;
    --placeholder: #9aaba0;
    --metric-bg: #263b3d;
    --metric-border: #3c5a5b;
    --shadow: 0 5px 20px rgba(0, 0, 0, .22);
    --focus: rgba(121, 182, 141, .25);
}
html[data-theme="light"] { color-scheme: light; }

/* Follow the operating-system/browser preference when Streamlit has no explicit theme */
@media (prefers-color-scheme: dark) {
    html:not([data-theme="light"]) {
        color-scheme: dark;
        --page-bg: #151d19;
        --surface: #202b25;
        --surface-alt: #26362d;
        --banner-bg: #29362d;
        --border: #3b5043;
        --text: #e8efe9;
        --muted: #b4c2b7;
        --heading: #b8d9c0;
        --green: #79b68d;
        --green-hover: #91c9a2;
        --input-bg: #18231d;
        --input-text: #f0f5f1;
        --placeholder: #9aaba0;
        --metric-bg: #263b3d;
        --metric-border: #3c5a5b;
        --shadow: 0 5px 20px rgba(0, 0, 0, .22);
        --focus: rgba(121, 182, 141, .25);
    }
}

/* Base typography and page */
html, body, [class*="css"], .stApp,
input, textarea, button, label, select {
    font-family: 'Noto Sans Armenian', sans-serif !important;
}

/* =========================================
   COMMUNITY STATISTICS - MOBILE IMPROVEMENT
   ========================================= */

@media screen and (max-width: 600px) {

    /* Statistics container */
    .st-key-community_stats {
        width: 100% !important;
        margin: 12px 0 !important;
    }

    /* Two columns instead of four */
    .st-key-community_stats [data-testid="stHorizontalBlock"] {
        display: grid !important;
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
        gap: 12px !important;
        width: 100% !important;
    }

    /* Make each column fit the grid */
    .st-key-community_stats [data-testid="column"] {
        width: 100% !important;
        min-width: 0 !important;
        flex: none !important;
        padding: 0 !important;
    }

    /* Statistic cards */
    .st-key-community_stats [data-testid="stMetric"] {
        box-sizing: border-box !important;
        min-height: 108px !important;
        height: 100% !important;
        padding: 14px 12px !important;
        border-radius: 15px !important;
        box-shadow: var(--shadow) !important;
        display: flex !important;
        flex-direction: column !important;
        justify-content: center !important;
        overflow-wrap: anywhere !important;
    }

    /* Labels */
    .st-key-community_stats [data-testid="stMetricLabel"] {
        justify-content: flex-start !important;
        margin-bottom: 7px !important;
    }

    .st-key-community_stats [data-testid="stMetricLabel"] p {
        font-size: 12px !important;
        line-height: 1.5 !important;
        font-weight: 700 !important;
        white-space: normal !important;
        overflow-wrap: anywhere !important;
    }

    /* Numbers */
    .st-key-community_stats [data-testid="stMetricValue"] {
        justify-content: flex-start !important;
        font-size: 25px !important;
        line-height: 1.2 !important;
        font-weight: 800 !important;
    }
}

/* Extra-small phones */
@media screen and (max-width: 360px) {

    .st-key-community_stats [data-testid="stHorizontalBlock"] {
        gap: 8px !important;
    }

    .st-key-community_stats [data-testid="stMetric"] {
        min-height: 96px !important;
        padding: 11px 9px !important;
        border-radius: 12px !important;
    }

    .st-key-community_stats [data-testid="stMetricLabel"] p {
        font-size: 11px !important;
    }

    .st-key-community_stats [data-testid="stMetricValue"] {
        font-size: 22px !important;
    }
}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stHeader"] {
    background: var(--page-bg) !important;
    color: var(--text) !important;
}
[data-testid="stMain"] {
    background: transparent !important;
}
.block-container {
    max-width: 1440px !important;
    width: 100% !important;
    padding: 2rem clamp(1rem, 4vw, 3.5rem) 3rem !important;
}

/* Hide Streamlit chrome */
header[data-testid="stHeader"], #MainMenu, footer {
    visibility: hidden;
    height: 0;
}

/* General text */
h1, h2, h3, h4, h5, h6,
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 {
    color: var(--heading) !important;
    font-weight: 800 !important;
}
h1 { font-size: clamp(1.9rem, 4vw, 2.7rem) !important; line-height: 1.25 !important; }
h2 { font-size: clamp(1.45rem, 3vw, 1.85rem) !important; }
h3 { font-size: 1.2rem !important; }
p, li, [data-testid="stMarkdownContainer"] {
    color: var(--text);
    line-height: 1.8;
}
small, [data-testid="stCaptionContainer"], .stCaption {
    color: var(--muted) !important;
}
hr {
    border-color: var(--border) !important;
    margin: 2rem 0 !important;
}

/* Top banner */
.top-banner {
    background: var(--banner-bg);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 22px 30px;
    margin-bottom: 28px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 14px;
    flex-wrap: wrap;
    box-shadow: var(--shadow);
}
.top-banner .brand {
    color: var(--heading);
    font-weight: 800;
    font-size: 22px;
}
.top-banner .sub {
    color: var(--muted);
    font-size: 14px;
}

/* Intro */
.intro-text {
    color: var(--text);
    font-size: 16px;
    line-height: 2;
    max-width: 850px;
}

/* Image placeholders and images */
.image-placeholder {
    width: 100%;
    background: var(--surface-alt);
    border: 2px dashed var(--border);
    border-radius: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    box-sizing: border-box;
    margin-bottom: 10px;
    padding: 16px;
}
.image-placeholder p {
    color: var(--heading) !important;
    font-weight: 700;
    margin: 8px 0 2px;
}
.image-placeholder small { color: var(--muted) !important; }
[data-testid="stImage"] img {
    border-radius: 16px;
    max-width: 100%;
    height: auto;
    object-fit: cover;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: var(--metric-bg);
    border: 1px solid var(--metric-border);
    border-radius: 18px;
    padding: 20px 14px;
    min-height: 118px;
    box-shadow: var(--shadow);
    transition: transform .2s ease, box-shadow .2s ease;
}
[data-testid="stMetric"]:hover {
    transform: translateY(-3px);
}
[data-testid="stMetricLabel"] {
    justify-content: center;
}
[data-testid="stMetricLabel"] p {
    color: var(--text) !important;
    font-size: 14px !important;
    font-weight: 700 !important;
}
[data-testid="stMetricValue"] {
    justify-content: center;
    color: var(--heading) !important;
    font-size: 2rem !important;
    font-weight: 800 !important;
}

/* Forms and form controls */
[data-testid="stForm"] {
    background: var(--surface);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: clamp(16px, 3vw, 30px);
    box-shadow: var(--shadow);
}
label, label p,
[data-testid="stWidgetLabel"] p {
    color: var(--text) !important;
    font-size: 14px !important;
    font-weight: 700 !important;
}
[data-baseweb="input"],
[data-baseweb="base-input"],
[data-baseweb="textarea"],
[data-baseweb="select"] > div {
    background: var(--input-bg) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    color: var(--input-text) !important;
}
input, textarea,
[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea {
    color: var(--input-text) !important;
    background: transparent !important;
    caret-color: var(--green) !important;
}
input::placeholder, textarea::placeholder {
    color: var(--placeholder) !important;
    opacity: 1 !important;
}
[data-baseweb="select"] * {
    color: var(--input-text) !important;
}
[data-baseweb="input"]:focus-within,
[data-baseweb="textarea"]:focus-within,
[data-baseweb="select"]:focus-within {
    border-color: var(--green) !important;
    box-shadow: 0 0 0 3px var(--focus) !important;
}

/* Dropdown popovers */
[data-baseweb="popover"],
[data-baseweb="menu"],
[role="listbox"] {
    background: var(--surface) !important;
    color: var(--text) !important;
    border: 1px solid var(--border) !important;
}
[role="option"] {
    color: var(--text) !important;
}
[role="option"]:hover {
    background: var(--surface-alt) !important;
}

/* Buttons */
div.stButton > button,
[data-testid="stFormSubmitButton"] button {
    background: var(--green) !important;
    color: #ffffff !important;
    border: 1px solid var(--green) !important;
    border-radius: 12px !important;
    padding: 11px 22px !important;
    font-weight: 700 !important;
    transition: background .2s ease, transform .2s ease;
}
div.stButton > button:hover,
[data-testid="stFormSubmitButton"] button:hover {
    background: var(--green-hover) !important;
    border-color: var(--green-hover) !important;
    transform: translateY(-1px);
}
div.stButton > button:focus,
[data-testid="stFormSubmitButton"] button:focus {
    box-shadow: 0 0 0 3px var(--focus) !important;
}

/* Only style explicitly bordered content blocks, not every vertical wrapper */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: var(--surface);
    color: var(--text);
    border: 1px solid var(--border) !important;
    border-radius: 16px;
    padding: 14px;
    box-shadow: var(--shadow);
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 12px;
    color: var(--text) !important;
}
[data-testid="stAlert"] p {
    color: inherit !important;
}

/* Footer */
.custom-footer {
    text-align: center;
    padding: 34px 20px;
    margin-top: 42px;
    background: var(--banner-bg);
    color: var(--text);
    border: 1px solid var(--border);
    border-radius: 18px;
}
.custom-footer h3 { color: var(--heading) !important; }
.custom-footer p, .custom-footer small { color: var(--muted) !important; }

/* Mobile */
@media (max-width: 768px) {
    .block-container {
        padding: 1rem 4% 2rem !important;
    }
    .top-banner {
        padding: 18px;
        border-radius: 14px;
    }
    .top-banner .brand { font-size: 18px; }
    .top-banner .sub { font-size: 13px; }
    [data-testid="stMetric"] {
        min-height: 100px;
        padding: 14px 10px;
    }
    [data-testid="stMetricValue"] { font-size: 1.55rem !important; }
    [data-testid="stForm"] { padding: 16px; }
}
@media (max-width: 400px) {
    .block-container { padding-left: 12px !important; padding-right: 12px !important; }
    [data-testid="stMetric"] { padding: 12px 7px; }
    [data-testid="stMetricLabel"] p { font-size: 12px !important; }
    [data-testid="stMetricValue"] { font-size: 1.3rem !important; }
}
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        transition-duration: .01ms !important;
        animation-duration: .01ms !important;
        scroll-behavior: auto !important;
    }
}
</style>
""")


# =====================================================
# TOP BANNER
# =====================================================

st.html("""
<div class="top-banner">
    <span class="brand">
         Մեր համայնքը՝ մեր ապագան
    </span>

    <span class="sub">
        Համայնքային նախաձեռնություններ և հաջողված պատմություններ
    </span>
</div>
""")


# =====================================================
# HERO / WELCOME SECTION
# =====================================================

hero_left, hero_right = st.columns([1.3, 0.9], gap="large")

with hero_left:

    st.title("Մեր համայնքը՝ մեր ապագան")

    st.subheader("Քո ձայնը կարող է փոխել մեր համայնքը")

    st.html("""
    <div class="intro-text">
        Մենք հավատում ենք, որ ավելի լավ համայնք կառուցվում է
        միասնական ջանքերով։

        <br><br>

        Այս հարթակի միջոցով կարող ենք բարձրաձայնել համայնքային
        խնդիրները, հետևել դրանց լուծման ընթացքին և միասին
        ստեղծել ավելի մաքուր, անվտանգ ու բարեկարգ միջավայր։
    </div>
    """)

    st.write("")

    st.success("Յուրաքանչյուր ձայն կարևոր է։ Միացիր փոփոխություններին։")

with hero_right:

    show_image(
        "community.png",
        height=300
    )


# =====================================================
# WIDE BANNER IMAGE
# =====================================================

st.write("")

show_image(
    "banner.png",
    height=220
)

st.divider()


# =====================================================
# COMMUNITY STATISTICS
# =====================================================

# Initialize default problems only once
if "problems" not in st.session_state:

    st.session_state.problems = [
        {
            "title": "Փողոցի լուսավորության խնդիր",
            "description": "Մեր փողոցի մի հատվածում գիշերային լուսավորությունը չի աշխատում։",
            "category": "Լուսավորություն",
            "status": "Ընթացքի մեջ"
        },
        {
            "title": "Աղբի կուտակում այգում",
            "description": "Այգու տարածքը մաքրվել է, և աղբի կուտակման խնդիրը լուծվել է։",
            "category": "Մաքրություն",
            "status": "Լուծված"
        }
    ]

problems = st.session_state.problems

total = len(problems)

solved = sum(
    1 for p in problems
    if p["status"] == "Լուծված"
)

in_progress = sum(
    1 for p in problems
    if p["status"] == "Ընթացքի մեջ"
)

reported = sum(
    1 for p in problems
    if p["status"] == "Բարձրաձայնված"
)

st.header("Համայնքի վիճակագրություն")

# Dedicated container for responsive statistics
with st.container(key="community_stats"):

    col1, col2, col3, col4 = st.columns(4, gap="large")

    with col1:
        st.metric("Բոլոր խնդիրները", total)

    with col2:
        st.metric("Լուծված", solved)

    with col3:
        st.metric("Ընթացքի մեջ", in_progress)

    with col4:
        st.metric("Բարձրաձայնված", reported)

st.divider()

# =====================================================
# COMMUNITY PHOTO GALLERY
# =====================================================

st.header(" Մեր համայնքը")

st.write(
    "Տեսնենք մեր համայնքի տարբեր հատվածները և այն վայրերը, "
    "որոնք միասին կարող ենք դարձնել ավելի լավը։"
)

photo1, photo2, photo3 = st.columns(3, gap="large")

with photo1:
    show_image("park.png", height=220)
    st.subheader("Կանաչ տարածքներ")
    st.caption("Մաքուր այգիներ և հանգստի գոտիներ։")

with photo2:
    show_image("roads.png", height=220)
    st.subheader("Ճանապարհներ")
    st.caption("Բարեկարգ և անվտանգ ճանապարհներ։")

with photo3:
    show_image("lighting.png", height=220)
    st.subheader("Փողոցների լուսավորություն")
    st.caption("Լուսավոր և անվտանգ փողոցներ։")

st.divider()


# =====================================================
# ADD NEW PROBLEM
# =====================================================

st.header(" Բարձրաձայնել նոր խնդիրը")

st.write(
    "Նկատե՞լ ես որևէ խնդիր համայնքում։ "
    "Ներկայացրու այն այստեղ, որպեսզի բոլորս տեղեկացված լինենք։"
)

with st.form("new_problem_form"):

    title = st.text_input(
        "Խնդրի վերնագիրը",
        placeholder="Օրինակ՝ Փողոցի մաքրության խնդիր"
    )

    description = st.text_area(
        "Խնդրի նկարագրությունը",
        placeholder="Նկարագրիր, թե ինչ խնդիր կա համայնքում...",
        height=150
    )

    category = st.selectbox(
        "Խնդրի կատեգորիան",
        [
            "Մաքրություն",
            "Լուսավորություն",
            "Ճանապարհներ",
            "Կանաչ տարածքներ",
            "Անվտանգություն",
            "Այլ"
        ]
    )

    submitted = st.form_submit_button(
        " Ավելացնել խնդիրը"
    )

    if submitted:

        if title.strip() and description.strip():

            new_problem = {
                "title": title.strip(),
                "description": description.strip(),
                "category": category,
                "status": "Բարձրաձայնված"
            }

            st.session_state.problems.append(new_problem)

            st.success("Խնդիրը հաջողությամբ ավելացվեց։")

            st.rerun()

        else:
            st.warning("Խնդրում ենք լրացնել բոլոր դաշտերը։")


st.divider()


# =====================================================
# DISPLAY PROBLEMS FUNCTION
# =====================================================

def display_problems(status, heading, message_type):

    st.header(heading)

    filtered = [
        (i, problem)
        for i, problem in enumerate(st.session_state.problems)
        if problem["status"] == status
    ]

    if not filtered:
        st.info("Այս բաժնում դեռ խնդիրներ չկան։")
        return

    for i, problem in filtered:

        with st.container(border=True):

            st.subheader(problem["title"])

            st.write(problem["description"])

            st.caption(
                "Կատեգորիա՝ " + problem["category"]
            )

            if message_type == "success":
                st.success("Կարգավիճակ՝ " + status)

            elif message_type == "info":
                st.info("Կարգավիճակ՝ " + status)

            else:
                st.warning("Կարգավիճակ՝ " + status)


# =====================================================
# PROBLEM SECTIONS
# =====================================================

display_problems(
    "Ընթացքի մեջ",
    "Ընթացքի մեջ գտնվող խնդիրներ",
    "info"
)

display_problems(
    "Լուծված",
    "Լուծված խնդիրներ",
    "success"
)

display_problems(
    "Բարձրաձայնված",
    "Նոր բարձրաձայնված խնդիրներ",
    "warning"
)


st.divider()


# =====================================================
# DID YOU KNOW SECTION
# =====================================================

st.header(" Գիտեի՞ր արդյոք")

info_left, info_right = st.columns([1, 1], gap="large")

with info_left:

    st.info("""
    Համայնքի յուրաքանչյուր բնակիչ կարող է իր գաղափարով
    և նախաձեռնությամբ նպաստել ավելի լավ ապագայի ստեղծմանը։

    Միասնական աշխատանքը կարող է փոխել մեր շրջապատը։
    """)

with info_right:

    show_image("image.avif", height=200)


# =====================================================
# FOOTER
# =====================================================

st.html("""
<div class="custom-footer">

    <h3>Մեր համայնքը՝ մեր ապագան</h3>

    <p>Միասին կարող ենք ավելին։</p>

    <p>
        Յուրաքանչյուր ձայն կարևոր է։
        Յուրաքանչյուր նախաձեռնություն՝ արժեքավոր։
    </p>

    <small>Համայնքային նախաձեռնությունների հարթակ</small>

</div>
""")
