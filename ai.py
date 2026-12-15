
import streamlit as st
import requests

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Համայնքային AI օգնական",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# GROK API CONFIGURATION
# =========================================================

API_URL = "https://api.x.ai/v1/chat/completions"
MODEL = "grok-4.7"


def get_api_key():
    """Read the API key securely from Streamlit Secrets."""

    try:
        key = st.secrets.get("XAI_API_KEY")

        if not key:
            xai_settings = st.secrets.get("xai", {})
            key = xai_settings.get("api_key")

        return key

    except Exception:
        return None


def grok_request(messages, max_tokens=1800):
    """Send a request to the official xAI API."""

    api_key = get_api_key()

    if not api_key:
        raise ValueError(
            "API key is missing. Configure XAI_API_KEY in Streamlit Secrets."
        )

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": messages,
        "temperature": 0.3,
        "max_tokens": max_tokens,
        "stream": False
    }

    response = requests.post(
        API_URL,
        headers=headers,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    data = response.json()

    return data["choices"][0]["message"]["content"].strip()


# =========================================================
# AI TRANSLATION AND PROBLEM-SOLVING PIPELINE
# =========================================================

def translate_to_english(armenian_question):

    messages = [
        {
            "role": "system",
            "content": """
You are a professional Armenian-to-English translator.

Translate the user's Armenian text into clear, natural English.

Rules:
- Preserve the original meaning.
- Preserve names and locations.
- Do not answer the question.
- Do not add explanations.
- Return only the English translation.
"""
        },
        {
            "role": "user",
            "content": armenian_question
        }
    ]

    return grok_request(messages, max_tokens=1000)


def solve_community_problem(english_question):

    messages = [
        {
            "role": "system",
            "content": """
You are an expert AI assistant specializing in community
development and community problem-solving.

Your task is to help residents understand and address
problems in their neighborhoods and communities.

IMPORTANT LANGUAGE RULE:
Think, reason, and write your entire response in ENGLISH.
The final response will be translated into Armenian separately.

YOUR RESPONSIBILITIES:

1. Understand the community problem.
2. Identify its possible causes.
3. Explain why the problem matters to residents.
4. Suggest realistic and practical solutions.
5. Identify the appropriate people or organizations
   that could help, such as:
   - Local municipality
   - Community administration
   - Relevant public services
   - Community organizations
   - Residents and volunteers
6. Suggest clear next steps.

RESPONSE STRUCTURE:

Problem:
Briefly explain the issue.

Possible causes:
Explain the likely reasons.

Suggested solutions:
Give practical, realistic suggestions.

Who can help:
Identify relevant authorities or organizations.

Next steps:
Give a short action plan.

IMPORTANT RULES:

- Answer specifically about community development.
- Do not invent local laws, municipal decisions,
  budgets, contacts, or official procedures.
- Clearly distinguish suggestions from verified facts.
- Do not claim that you have contacted authorities
  or personally resolved a problem.
- Never encourage dangerous activities or unauthorized
  repairs of public infrastructure.
- Encourage residents to involve appropriate adults
  and responsible public authorities when necessary.
- If the question is unclear, ask for clarification.
- If the question is unrelated to community issues,
  politely explain your specialization.
- Be constructive, respectful, and easy to understand.
- Avoid unnecessary technical language.

Return the complete answer in ENGLISH only.
"""
        },
        {
            "role": "user",
            "content": english_question
        }
    ]

    return grok_request(messages, max_tokens=2200)


def translate_to_armenian(english_answer):

    messages = [
        {
            "role": "system",
            "content": """
You are a professional English-to-Armenian translator.

Translate the entire English response into natural,
fluent, grammatically correct Eastern Armenian.

Rules:
- Preserve the complete meaning.
- Do not summarize or omit information.
- Keep headings and numbered lists.
- Preserve names and organization names appropriately.
- Use natural Armenian terminology.
- Do not add your own explanations.
- Return Armenian text only.
"""
        },
        {
            "role": "user",
            "content": english_answer
        }
    ]

    return grok_request(messages, max_tokens=2500)


def process_question(armenian_question):

    # STEP 1: Armenian -> English
    english_question = translate_to_english(
        armenian_question
    )

    # STEP 2: Solve the problem in English
    english_answer = solve_community_problem(
        english_question
    )

    # STEP 3: English -> Armenian
    armenian_answer = translate_to_armenian(
        english_answer
    )

    return armenian_answer


# =========================================================
# CUSTOM DESIGN
# =========================================================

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
    margin-bottom: 35px;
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
    margin: 32px 0 !important;
}

/* INTRODUCTION */

.intro-card {
    background: var(--card);
    border: 1px solid var(--card-border);
    border-radius: 18px;
    padding: 25px 30px;
    margin-bottom: 20px;
    box-shadow: 0 5px 15px rgba(42,90,64,.05);
}

/* CHAT INPUT */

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
[data-baseweb="textarea"] {
    background: var(--input-bg) !important;
    border: 1px solid #dce4d8 !important;
    border-radius: 12px !important;
}

textarea {
    color: #25372b !important;
}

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

/* ANSWER CARD */

.answer-card {
    background: var(--card);
    border: 1px solid var(--card-border);
    border-left: 5px solid var(--green);
    border-radius: 16px;
    padding: 25px;
    margin: 15px 0;
    box-shadow: 0 5px 15px rgba(42,90,64,.06);
}

/* CHAT MESSAGES */

[data-testid="stChatMessage"] {
    background: var(--card);
    border: 1px solid var(--card-border);
    border-radius: 15px;
    padding: 18px;
    margin-bottom: 15px;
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

</style>
""")


# =========================================================
# TOP BANNER
# =========================================================

st.html("""
<div class="top-banner">
    <span class="brand">
        🌿 Մեր համայնքը՝ մեր ապագան
    </span>

    <span class="sub">
        Համայնքային նախաձեռնություններ և հաջողված պատմություններ
    </span>
</div>
""")


# =========================================================
# PAGE INTRODUCTION
# =========================================================

st.title("Համայնքային AI օգնական")

st.subheader(
    "Միասին գտնենք մեր համայնքի խնդիրների լուծումները"
)

st.write("""
Ունե՞ս գաղափար, հարց կամ խնդիր, որը վերաբերում է
քո համայնքին։

Նկարագրիր այն հայերենով։ Մեր AI օգնականը կվերլուծի
հարցը, կառաջարկի հնարավոր լուծումներ և կներկայացնի
գործնական քայլեր՝ քո լեզվով։
""")

st.info(
    "Գրիր հայերենով։ AI-ն կվերլուծի հարցը անգլերենով "
    "և պատասխանը կներկայացնի հայերենով։"
)

st.divider()


# =========================================================
# SESSION STATE
# =========================================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# =========================================================
# CHAT HISTORY
# =========================================================

st.header("💬 Մեր զրույցը")

if not st.session_state.chat_history:

    st.markdown = st.write

    st.info(
        "Դեռ հարցեր չկան։ Գրիր քո առաջին հարցը և սկսիր զրույցը։"
    )

else:

    for item in st.session_state.chat_history:

        with st.chat_message("user"):
            st.write(item["question"])

        with st.chat_message("assistant"):
            st.write(item["answer"])


st.divider()


# =========================================================
# QUESTION FORM
# =========================================================

st.header("✍️ Ներկայացրու քո հարցը")

with st.form("community_ai_form", clear_on_submit=True):

    question = st.text_area(
        "Քո հարցը կամ համայնքային խնդիրը",
        placeholder=(
            "Օրինակ՝ Մեր համայնքի այգում աղբը հաճախ չի հավաքվում։ "
            "Ի՞նչ լուծումներ կարելի է առաջարկել։"
        ),
        height=150
    )

    submitted = st.form_submit_button(
        "🌿 Հարցնել AI օգնականին",
        use_container_width=True
    )


# =========================================================
# PROCESS QUESTION
# =========================================================

if submitted:

    if not question.strip():

        st.warning("Խնդրում ենք գրել ձեր հարցը։")

    else:

        try:

            with st.spinner(
                "AI օգնականը վերլուծում է հարցը և պատրաստում պատասխանը..."
            ):

                answer = process_question(
                    question.strip()
                )

            st.session_state.chat_history.append({
                "question": question.strip(),
                "answer": answer
            })

            st.success("Պատասխանը պատրաստ է։")

            st.rerun()

        except ValueError:

            st.error(
                "API բանալին կարգավորված չէ։ "
                "Խնդրում ենք ստուգել Streamlit Secrets-ը։"
            )

        except requests.Timeout:

            st.error(
                "AI ծառայությունը երկար ժամանակ չի պատասխանում։ "
                "Խնդրում ենք փորձել ավելի ուշ։"
            )

        except requests.RequestException:

            st.error(
                "Չհաջողվեց միանալ Grok AI ծառայությանը։ "
                "Ստուգեք ինտերնետային կապը և API կարգավորումները։"
            )

        except (KeyError, IndexError, TypeError, ValueError) as error:

            st.error(
                "AI պատասխանը մշակելիս սխալ առաջացավ։ "
                "Խնդրում ենք կրկին փորձել։"
            )

        except Exception:

            st.error(
                "Անսպասելի սխալ առաջացավ։ Խնդրում ենք կրկին փորձել։"
            )


# =========================================================
# CLEAR CONVERSATION
# =========================================================

if st.session_state.chat_history:

    if st.button("🗑 Մաքրել զրույցը"):

        st.session_state.chat_history = []

        st.rerun()


# =========================================================
# FOOTER
# =========================================================

st.html("""
<div class="custom-footer">

    <h3>🌿 Մեր համայնքը՝ մեր ապագան</h3>

    <p>Միասին կարող ենք գտնել լուծումներ և ստեղծել փոփոխություններ։</p>

    <small>Համայնքային AI օգնական</small>

</div>
""")
