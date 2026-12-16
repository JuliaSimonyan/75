
import streamlit as st
from pathlib import Path

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Մեր համայնքը՝ մեր ապագան",
    page_icon="",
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
}

html, body, [class*="css"], .stApp,
input, textarea, button, label {
    font-family: 'Noto Sans Armenian', sans-serif !important;
}

.stApp {
    background: var(--bg);
    color: #25372b;
}

/* HIDE STREAMLIT DEFAULT ELEMENTS */

header[data-testid="stHeader"],
#MainMenu,
footer {
    display: none;
}

/* FULL WIDTH */

.block-container {
    max-width: 100% !important;
    width: 100% !important;
    padding: 2rem 5% 3rem 5% !important;
}

/* TOP BANNER */

.top-banner {
    background: var(--banner);
    border: 1px solid #d8cfb8;
    border-radius: 16px;
    padding: 24px 35px;
    margin-bottom: 30px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 15px;
    flex-wrap: wrap;
    box-shadow: 0 4px 15px rgba(42,90,64,.06);
}

.top-banner .brand {
    color: var(--green-title);
    font-weight: 800;
    font-size: 22px;
}

.top-banner .sub {
    color: #526052;
    font-size: 14px;
}

/* HEADINGS */

h1, h2, h3 {
    color: var(--green-title) !important;
    font-weight: 800 !important;
}

h1 {
    font-size: 2.7rem !important;
}

h2 {
    font-size: 1.8rem !important;
}

h3 {
    font-size: 1.2rem !important;
}

p {
    line-height: 1.8;
    color: #35443a;
}

hr {
    border-color: #c7d4c1 !important;
    margin: 35px 0 !important;
}

/* INTRODUCTION */

.intro-text {
    font-size: 16px;
    line-height: 2;
    color: #405044;
    max-width: 850px;
}

/* IMAGE PLACEHOLDERS */

.image-placeholder {
    width: 100%;
    background: #d7e2d4;
    border: 2px dashed #9caf9b;
    border-radius: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    box-sizing: border-box;
    margin-bottom: 10px;
}

.image-placeholder p {
    color: var(--green-title);
    font-weight: 700;
    margin: 8px 0 2px 0;
}

.image-placeholder small {
    color: #647568;
}

/* IMAGE ROUNDING */

[data-testid="stImage"] img {
    border-radius: 16px;
    object-fit: cover;
}

/* STATISTICS */

[data-testid="stMetric"] {
    background: var(--blue-soft);
    border: 1px solid #c2d8df;
    border-radius: 18px;
    padding: 24px 15px;
    min-height: 125px;
    text-align: center;
    box-shadow: 0 5px 15px rgba(42,90,64,.07);
    transition: .2s;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    box-shadow: 0 9px 20px rgba(42,90,64,.12);
}

[data-testid="stMetricLabel"] {
    justify-content: center;
}

[data-testid="stMetricLabel"] p {
    color: var(--green-title) !important;
    font-size: 14px !important;
    font-weight: 700 !important;
}

[data-testid="stMetricValue"] {
    justify-content: center;
    color: var(--green) !important;
    font-size: 2rem !important;
    font-weight: 800 !important;
}

/* FORM */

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
[data-baseweb="base-input"],
[data-baseweb="textarea"],
[data-baseweb="select"] > div {
    background: var(--input-bg) !important;
    border: 1px solid #dce4d8 !important;
    border-radius: 12px !important;
}

input, textarea {
    color: #25372b !important;
}

[data-baseweb="input"]:focus-within,
[data-baseweb="textarea"]:focus-within {
    border-color: var(--green) !important;
    box-shadow: 0 0 0 3px rgba(42,90,64,.13) !important;
}

/* BUTTONS */

div.stButton > button,
[data-testid="stFormSubmitButton"] button {
    background: var(--green) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 12px 25px !important;
    font-weight: 700 !important;
    transition: .2s;
}

div.stButton > button:hover,
[data-testid="stFormSubmitButton"] button:hover {
    background: var(--green-dark) !important;
    transform: translateY(-2px);
}

/* PROBLEM CARDS */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: var(--card);
    border: 1px solid var(--card-border) !important;
    border-radius: 16px;
    padding: 15px;
    box-shadow: 0 5px 15px rgba(42,90,64,.05);
}

/* ALERTS */

[data-testid="stAlert"] {
    border-radius: 12px;
    border: none;
}

/* FOOTER */

.custom-footer {
    text-align: center;
    padding: 40px 20px;
    margin-top: 45px;
    background: var(--banner);
    border-radius: 16px;
}

.custom-footer h3 {
    color: var(--green-title);
    font-size: 1.5rem;
}

/* RESPONSIVE */

@media (max-width: 768px) {

    .block-container {
        padding: 1rem 4% 2rem 4% !important;
    }

    h1 {
        font-size: 2rem !important;
    }

    .top-banner {
        padding: 20px;
    }

    .top-banner .brand {
        font-size: 18px;
    }

    [data-testid="stForm"] {
        padding: 18px;
    }
}
@media screen and only (max-width: 400px) {
[data-testid="stMetric"] {width: 80%;
    margin: 0 auto;
}s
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

problems = st.session_state.get("problems", [])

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

st.header(" Համայնքի վիճակագրություն")

col1, col2, col3, col4 = st.columns(4, gap="large")

col1.metric("Բոլոր խնդիրները", total)
col2.metric("Լուծված", solved)
col3.metric("Ընթացքի մեջ", in_progress)
col4.metric("Բարձրաձայնված", reported)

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

    show_image("community.png", height=200)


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
