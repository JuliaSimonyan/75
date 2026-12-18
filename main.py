
import streamlit as st

st.set_page_config(
    page_title="Մեր համայնքը՝ մեր ապագան",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed"
)

Home = st.Page("home.py", title="Գլխավոր էջ", default=True)
Chat = st.Page("xndirner.py", title="Խնդիրներ")
Ai = st.Page("ai.py", title="AI օգնական")
Login = st.Page("web2.py", title="Մուտք")
Register = st.Page("web1.py", title="Գրանցում")

pg = st.navigation(
    [Home, Chat, Ai, Login, Register],
    position="hidden"
)

st.html("""

<style>
.stApp {
    background: #eaf6ff;
}

header[data-testid="stHeader"] {
    display: none !important;
}

[data-testid="stMainBlockContainer"] {
    padding-top: 1.5rem;
}

/* Desktop navigation */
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

/* Hide Streamlit sidebar controls */
[data-testid="stSidebarCollapsedControl"],
[data-testid="stSidebarCollapseButton"],
[data-testid="collapsedControl"] {
    display: none !important;
}

/* Hide the custom hamburger popover on desktop */
@media (min-width: 769px) {
    [data-testid="stPopover"] {
        display: none !important;
    }
}

/* Mobile */
@media (max-width: 768px) {
    [data-testid="stHorizontalBlock"]:has(
        [data-testid="stPageLink"]
    ) {
        display: none !important;
    }

    [data-testid="stPopover"] {
        display: block !important;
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
# Put the popover inside a container we can identify.

with st.container():
    with st.popover("☰", use_container_width=False):
        st.page_link(Home, label="Գլխավոր էջ", use_container_width=True)
        st.page_link(Chat, label="Խնդիրներ", use_container_width=True)
        st.page_link(Ai, label="AI օգնական", use_container_width=True)
        st.page_link(Login, label="Մուտք", use_container_width=True)
        st.page_link(Register, label="Գրանցում", use_container_width=True)

pg.run()
