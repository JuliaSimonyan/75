
import os
import hmac
import streamlit as st
import requests

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Համայնքային AI օգնական",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# LOGIN PROTECTION
# =========================================================

if not st.session_state.get("logged_in", False):
    st.warning("Այս էջից օգտվելու համար նախ պետք է մուտք գործեք։")
    st.page_link("pages/2_Login.py", label="Անցնել մուտքի էջ")
    st.stop()

# Get the logged-in user's information.
current_user = st.session_state.get("user", {})
if not isinstance(current_user, dict):
    current_user = {}

user_name = (
    current_user.get("first_name")
    or current_user.get("login")
    or "Օգտատեր"
)

# =========================================================
# AI CONFIGURATION
# =========================================================

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

DEFAULT_GROQ_MODEL = "openai/gpt-oss-20b"
DEFAULT_OLLAMA_MODEL = "llama3.2:1b"
DEFAULT_OLLAMA_URL = "http://localhost:11434"

PROVIDERS = ("Groq AI", "Ollama")


class AIServiceError(Exception):
    """Readable errors from AI providers."""
    pass


# =========================================================
# SETTINGS
# =========================================================

def get_secret(name, default=None):
    """Read configuration from Streamlit Secrets or environment."""

    try:
        value = st.secrets.get(name)
        if value is not None:
            return value
    except Exception:
        pass

    return os.environ.get(name, default)


def get_api_key():
    key = get_secret("GROQ_API_KEY")

    if not key:
        return None

    return str(key).strip() or None


def get_groq_model():
    return str(
        get_secret("GROQ_MODEL", DEFAULT_GROQ_MODEL)
    ).strip()


def get_ollama_model():
    return str(
        get_secret("OLLAMA_MODEL", DEFAULT_OLLAMA_MODEL)
    ).strip()


def get_ollama_url():
    return str(
        get_secret("OLLAMA_BASE_URL", DEFAULT_OLLAMA_URL)
    ).strip().rstrip("/")


# =========================================================
# COMMON RESPONSE VALIDATION
# =========================================================

def extract_groq_answer(data):
    try:
        answer = data["choices"][0]["message"]["content"]

        if not isinstance(answer, str) or not answer.strip():
            raise ValueError("Empty response")

        return answer.strip()

    except (KeyError, IndexError, TypeError, ValueError):
        raise AIServiceError(
            "Groq-ը վերադարձրել է դատարկ կամ սխալ պատասխան։"
        )


def extract_ollama_answer(data):
    try:
        answer = data["message"]["content"]

        if not isinstance(answer, str) or not answer.strip():
            raise ValueError("Empty response")

        return answer.strip()

    except (KeyError, TypeError, ValueError):
        raise AIServiceError(
            "Ollama-ը վերադարձրել է դատարկ կամ սխալ պատասխան։"
        )


# =========================================================
# GROQ API
# =========================================================

def groq_request(messages, max_tokens=1800):

    api_key = get_api_key()

    if not api_key:
        raise AIServiceError(
            "Groq API բանալին բացակայում է։ "
            "Կարգավորիր GROQ_API_KEY-ը Streamlit Secrets-ում։"
        )

    model = get_groq_model()

    if not model:
        raise AIServiceError("Groq մոդելի անունը նշված չէ։")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": model,
        "messages": messages,
        "temperature": 0.3,
        "max_completion_tokens": max_tokens,
        "stream": False
    }

    try:
        response = requests.post(
            GROQ_API_URL,
            headers=headers,
            json=payload,
            timeout=(15, 180)
        )

    except requests.exceptions.Timeout:
        raise AIServiceError(
            "Groq-ի պատասխանը ուշանում է։ Փորձիր կրկին։"
        )

    except requests.exceptions.ConnectionError:
        raise AIServiceError(
            "Չհաջողվեց միանալ Groq սերվերին։"
        )

    except requests.exceptions.RequestException as error:
        raise AIServiceError(f"Groq կապի սխալ՝ {error}")

    if response.status_code == 401:
        raise AIServiceError(
            "Groq API բանալին սխալ է կամ անվավեր։"
        )

    if response.status_code == 403:
        raise AIServiceError(
            "Groq-ը մերժել է հարցումը։ Ստուգիր API հասանելիությունը։"
        )

    if response.status_code == 404:
        raise AIServiceError(
            f"Groq մոդելը չի գտնվել՝ {model}։ "
            "Ստուգիր մոդելի անունը։"
        )

    if response.status_code == 429:
        raise AIServiceError(
            "Groq-ի հարցումների սահմանաչափը լրացել է։ "
            "Փորձիր ավելի ուշ։"
        )

    if not response.ok:
        raise AIServiceError(
            f"Groq API սխալ ({response.status_code}): "
            f"{response.text[:500]}"
        )

    try:
        data = response.json()
    except ValueError:
        raise AIServiceError(
            "Groq-ը վերադարձրել է անվավեր JSON պատասխան։"
        )

    return extract_groq_answer(data)


# =========================================================
# OLLAMA API
# =========================================================

def ollama_request(messages, max_tokens=1800):

    base_url = get_ollama_url()
    model = get_ollama_model()

    if not base_url:
        raise AIServiceError(
            "Ollama սերվերի հասցեն կարգավորված չէ։"
        )

    if not model:
        raise AIServiceError(
            "Ollama մոդելի անունը նշված չէ։"
        )

    url = f"{base_url}/api/chat"

    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": 0.3,
            "num_predict": max_tokens
        }
    }

    try:
        response = requests.post(
            url,
            json=payload,
            timeout=(15, 240)
        )

    except requests.exceptions.Timeout:
        raise AIServiceError(
            "Ollama-ի պատասխանը ուշանում է։"
        )

    except requests.exceptions.ConnectionError:
        raise AIServiceError(
            "Չհաջողվեց միանալ Ollama-ին։ "
            "Ստուգիր սերվերի հասցեն և հասանելիությունը։"
        )

    except requests.exceptions.RequestException as error:
        raise AIServiceError(f"Ollama կապի սխալ՝ {error}")

    if response.status_code == 404:
        raise AIServiceError(
            f"Ollama մոդելը չի գտնվել՝ {model}։ "
            "Ստուգիր մոդելի առկայությունը սերվերում։"
        )

    if response.status_code == 400:
        raise AIServiceError(
            f"Ollama-ը մերժել է հարցումը՝ {response.text[:500]}"
        )

    if not response.ok:
        raise AIServiceError(
            f"Ollama API սխալ ({response.status_code}): "
            f"{response.text[:500]}"
        )

    try:
        data = response.json()
    except ValueError:
        raise AIServiceError(
            "Ollama-ը վերադարձրել է անվավեր JSON պատասխան։"
        )

    return extract_ollama_answer(data)


# =========================================================
# COMMON AI FUNCTION
# =========================================================

def ai_request(provider, messages, max_tokens=1800):

    if not isinstance(provider, str):
        raise AIServiceError(
            "AI ծառայության ընտրությունը սխալ է։"
        )

    provider = provider.strip().casefold()

    if provider == "groq ai".casefold():
        return groq_request(messages, max_tokens)

    if provider == "ollama":
        return ollama_request(messages, max_tokens)

    raise AIServiceError(
        f"Չճանաչված AI ծառայություն՝ {provider}։ "
        f"Հասանելի ծառայություններ՝ {', '.join(PROVIDERS)}։"
    )


# =========================================================
# TRANSLATION: ARMENIAN -> ENGLISH
# =========================================================

def translate_to_english(question, provider):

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
            "content": question
        }
    ]

    return ai_request(provider, messages, 1000)


# =========================================================
# COMMUNITY PROBLEM SOLVING
# =========================================================

def solve_community_problem(question, provider):

    messages = [
        {
            "role": "system",
            "content": """
You are an AI assistant specializing in community
development and community problem-solving.

Think and write entirely in ENGLISH.

Your task is to help residents understand and address
problems in their neighborhoods and communities.

YOUR RESPONSIBILITIES:

1. Understand the community problem.
2. Identify possible causes.
3. Explain why the problem matters to residents.
4. Suggest realistic and practical solutions.
5. Identify people or organizations that could help:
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

- Focus on community development.
- Do not invent laws, budgets, contacts or official procedures.
- Distinguish suggestions from verified facts.
- Do not claim to have contacted authorities.
- Never encourage dangerous activities or unauthorized
  repairs of public infrastructure.
- Encourage residents to involve responsible adults
  and appropriate public authorities when necessary.
- If the question is unclear, ask for clarification.
- If unrelated to community issues, politely explain
  your specialization.
- Be constructive, respectful and easy to understand.
- Return the complete answer in ENGLISH only.
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]

    return ai_request(provider, messages, 2200)


# =========================================================
# TRANSLATION: ENGLISH -> ARMENIAN
# =========================================================

def translate_to_armenian(answer, provider):

    messages = [
        {
            "role": "system",
            "content": """
You are a professional English-to-Armenian translator.

Translate the entire English response into natural,
fluent and grammatically correct Eastern Armenian.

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
            "content": answer
        }
    ]

    return ai_request(provider, messages, 2500)


# =========================================================
# COMPLETE QUESTION PIPELINE
# =========================================================

def process_question(question, provider):

    if not question or not question.strip():
        raise AIServiceError("Հարցը դատարկ է։")

    english_question = translate_to_english(
        question.strip(),
        provider
    )

    english_answer = solve_community_problem(
        english_question,
        provider
    )

    armenian_answer = translate_to_armenian(
        english_answer,
        provider
    )

    if not armenian_answer.strip():
        raise AIServiceError(
            "Չհաջողվեց ստանալ վերջնական պատասխանը։"
        )

    return armenian_answer


# =========================================================
# DESIGN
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

.block-container {
    max-width: 100% !important;
    width: 100% !important;
    padding: 2rem 5% 3rem 5% !important;
}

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

[data-testid="stChatMessage"] {
    background: var(--card);
    border: 1px solid var(--card-border);
    border-radius: 15px;
    padding: 18px;
    margin-bottom: 15px;
}

[data-testid="stAlert"] {
    border-radius: 12px;
    border: none;
}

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

/* Dark mode support */

@media (prefers-color-scheme: dark) {
    :root {
        --bg: #18231c;
        --banner: #26372b;
        --card: #202e24;
        --card-border: #3b5140;
        --green: #477c5a;
        --green-dark: #376448;
        --green-title: #c3dec6;
        --input-bg: #29392e;
    }

    .stApp {
        background: var(--bg);
        color: #e5eee6;
    }

    .top-banner .sub,
    p {
        color: #d0ddd2;
    }

    label p {
        color: #c3dec6 !important;
    }

    textarea {
        color: #edf5ee !important;
    }

    [data-testid="stChatMessage"] {
        color: #edf5ee;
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
        Մեր համայնքը՝ մեր ապագան
    </span>

    <span class="sub">
        Համայնքային նախաձեռնություններ և հաջողված պատմություններ
    </span>
</div>
""")


# =========================================================
# USER INFORMATION AND LOGOUT
# =========================================================

user_col, logout_col = st.columns([5, 1])

with user_col:
    st.caption(f"Բարի գալուստ, {user_name}։")

with logout_col:
    if st.button("Ելք", use_container_width=True):
        st.session_state["logged_in"] = False
        st.session_state.pop("user", None)
        st.session_state.pop("chat_history", None)
        st.switch_page("pages/2_Login.py")


# =========================================================
# INTRODUCTION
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

st.header("Մեր զրույցը")

if not st.session_state.chat_history:

    st.info(
        "Դեռ հարցեր չկան։ Գրիր քո առաջին հարցը և սկսիր զրույցը։"
    )

else:

    for item in st.session_state.chat_history:

        with st.chat_message("user"):
            st.write(item["question"])

        with st.chat_message("assistant"):
            st.write(item["answer"])

            if item.get("provider"):
                st.caption(
                    f"AI ծառայություն՝ {item['provider']}"
                )


st.divider()


# =========================================================
# QUESTION FORM
# =========================================================

st.header("Ներկայացրու քո հարցը")

with st.form(
    "community_ai_form",
    clear_on_submit=True
):

    provider = st.selectbox(
        "Ընտրիր AI ծառայությունը",
        options=list(PROVIDERS),
        index=0,
        help=(
            "Groq-ը աշխատում է Groq API-ով, "
            "իսկ Ollama-ն՝ իր հասանելի սերվերով։"
        )
    )

    question = st.text_area(
        "Քո հարցը կամ համայնքային խնդիրը",
        placeholder=(
            "Օրինակ՝ Մեր համայնքի այգում աղբը հաճախ չի հավաքվում։ "
            "Ի՞նչ լուծումներ կարելի է առաջարկել։"
        ),
        height=150
    )

    submitted = st.form_submit_button(
        "Հարցնել AI օգնականին",
        use_container_width=True
    )


# =========================================================
# PROCESS QUESTION
# =========================================================

if submitted:

    if not question or not question.strip():

        st.warning("Խնդրում ենք գրել ձեր հարցը։")

    else:

        try:

            with st.spinner(
                f"{provider}-ը վերլուծում է հարցը..."
            ):

                answer = process_question(
                    question.strip(),
                    provider
                )

            st.session_state.chat_history.append({
                "question": question.strip(),
                "answer": answer,
                "provider": provider
            })

            st.success("Պատասխանը պատրաստ է։")
            st.rerun()

        except AIServiceError as error:

            st.error(str(error))

        except Exception:
            st.error(
                "Անսպասելի սխալ առաջացավ։ "
                "Ստուգիր կարգավորումները և կրկին փորձիր։"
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

    <h3>Մեր համայնքը՝ մեր ապագան</h3>

    <p>
        Միասին կարող ենք գտնել լուծումներ և ստեղծել փոփոխություններ։
    </p>

    <small>Համայնքային AI օգնական</small>

</div>
""")
