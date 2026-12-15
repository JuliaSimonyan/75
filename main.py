
import streamlit as st

st.set_page_config(
    page_title="Սովորիր անսահման",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed"
)

Home = st.Page("home.py", title="Գլխավոր էջ", default=True)
Chat = st.Page("xndirner.py", title="Խնդիրներ")
Ai = st.Page("ai.py", title="AI օգնական")
Login = st.Page("web1.py", title="Մուտք")
Register = st.Page("web2.py", title="Գրանցում")

pg = st.navigation(
    [Home, Chat, Ai, Login, Register],
    position="hidden"
)

# Styling
st.html("""
<style>
.stApp {
    background: #eaf6ff;
}

header[data-testid="stHeader"] {
    display: none;
}

[data-testid="stMainBlockContainer"] {
    padding-top: 1.5rem;
}

/* Desktop navigation */
.desktop-menu {
    display: block;
}

[data-testid="stPageLink"] {
    display: flex;
    justify-content: center;
}

[data-testid="stPageLink"] a {
    width: 100%;
    min-width: max-content;
    min-height: 44px;
    padding: 10px 16px;
    border-radius: 12px;
    white-space: nowrap;
    justify-content: center;
    box-sizing: border-box;
}

[data-testid="stPageLink"] a:hover {
    background: #d9efff;
    border-color: #9bcce9;
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(40, 100, 150, 0.13);
}

/* Mobile menu */
.mobile-menu {
    display: none;
}

/* Responsive layout */
@media (max-width: 768px) {
    [data-testid="stHorizontalBlock"]:has(
        [data-testid="stPageLink"]
    ) {
        display: none !important;
    }

    .mobile-menu {
        display: block;
    }

    [data-testid="stMainBlockContainer"] {
        padding: 1rem 1rem 2rem 1rem;
    }
}
/* Hide sidebar toggle on large screens */
/* Hide Streamlit sidebar toggle on all screen sizes */
[data-testid="stSidebarCollapsedControl"],
[data-testid="stSidebarCollapseButton"] {
    display: none !important;
}

/* Mobile menu hidden on desktop */
.mobile-menu {
    display: none;
}

/* Mobile layout */
@media (max-width: 768px) {
    [data-testid="stHorizontalBlock"]:has(
        [data-testid="stPageLink"]
    ) {
        display: none !important;
    }

    .mobile-menu {
        display: block;
    }

    [data-testid="stMainBlockContainer"] {
        padding: 1rem 1rem 2rem 1rem;
    }
}
</style>
""")

# Desktop navigation
left, home_col, chat_col, ai_col, login_col, register_col, right = st.columns(
    [5, 1.5, 1.5, 1.5, 1.2, 1.5, 5],
    gap="small",
    vertical_alignment="center"
)

with home_col:
    st.page_link(Home, label="Գլխավոր էջ")

with chat_col:
    st.page_link(Chat, label="Խնդիրներ")

with ai_col:
    st.page_link(Ai, label="AI օգնական")

with login_col:
    st.page_link(Login, label="Մուտք")

with register_col:
    st.page_link(Register, label="Գրանցում")

# Mobile navigation
with st.container():
    st.html('<div class="mobile-menu"></div>')

    with st.popover("☰", use_container_width=False):
        st.page_link(Home, label=" Գլխավոր էջ", use_container_width=True)
        st.page_link(Chat, label="Խնդիրներ", use_container_width=True)
        st.page_link(Ai, label=" AI օգնական", use_container_width=True)
        st.page_link(Login, label=" Մուտք", use_container_width=True)
        st.page_link(Register, label=" Գրանցում", use_container_width=True)

pg.run()
