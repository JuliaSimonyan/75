
import streamlit as st

# Էջի ընդհանուր կարգավորումներ
st.set_page_config(
    page_title="Մեր Համայնքը՝ Մեր Ապագան | Լուծված Խնդիրներ",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Տվյալների բազա (օրինակ)
issues_data = [
    {
        "id": 1,
        "title": "ՆՈՐՈԳՎԱԾ ՃԱՆԱՊԱՐՀ",
        "address": "Տերյան փողոց 15",
        "before_img": "https://images.unsplash.com/photo-1515162816999-a0c47dc192f7?auto=format&fit=crop&w=500&q=60",
        "after_img": "https://images.unsplash.com/photo-1584467541268-b040f83be3fd?auto=format&fit=crop&w=500&q=60",
        "category": "#ԲԱՐԵԿԱՐԳՈՒՄ",
        "reported_date": "10.10.2026",
        "solved_date": "24.10.2026",
        "days": 14,
        "solved_by": "ԼՈՒԾՎԱԾ Է ՀԱՄԱՅՆՔԻ ԿՈՂՄԻՑ",
        "story": "Բնակիչների ահազանգից հետո համայնքի ակտիվ խումբը և համապատասխան ծառայությունները համատեղ ուժերով վերանորոգեցին վնասված ասֆալտապատ հատվածը՝ ապահովելով անվտանգ երթևեկություն։"
    },
    {
        "id": 2,
        "title": "ՄԱՔՐՎԱԾ ԵՎ ԿԱՆԱՉԱՊԱՏՎԱԾ ՏԱՐԱԾՔ",
        "address": "Կենտրոնական պուրակ",
        "before_img": "https://images.unsplash.com/photo-1530587191325-3db32d826c18?auto=format&fit=crop&w=500&q=60",
        "after_img": "https://images.unsplash.com/photo-1519331379826-f10be5486c6f?auto=format&fit=crop&w=500&q=60",
        "category": "#ԱՂԲԱՀԱՆՈՒԹՅՈՒՆ",
        "reported_date": "20.10.2026",
        "solved_date": "05.11.2026",
        "days": 16,
        "solved_by": "ԼՈՒԾՎԱԾ Է ԿԱՄԱՎՈՐՆԵՐԻ ՈՒԺԵՐՈՎ",
        "story": "Ավելի քան 40 կամավորներ մասնակցեցին շաբաթօրյակին․ տարածքը մաքրվեց կուտակված աղբից, տեղադրվեցին նոր աղբամաններ և տնկվեցին 25 դեկորատիվ ծառեր։"
    }
]

participants_data = [
    {"initials": "ԱՀ", "name": "Արամ Հ.", "role": "Բնակիչ"},
    {"initials": "ԼՄ", "name": "Լիանա Մ.", "role": "Առաջնորդ"},
    {"initials": "ՏՊ", "name": "Տիգրան Պ.", "role": "Կամավոր"},
    {"initials": "ԱԳ", "name": "Աննա Գ.", "role": "Աջակից"},
    {"initials": "ԴՔ", "name": "Դավիթ Ք.", "role": "Ինժեներ"},
    {"initials": "ՍՀ", "name": "Սոնա Հ.", "role": "Երիտասարդ"},
    {"initials": "ՀՍ", "name": "Հայկ Ս.", "role": "Մեդիա"},
    {"initials": "ՎՔ", "name": "Վարդան Ք.", "role": "Համակարգող"},
]

# Հատուկ CSS՝ բնօրինակ դիզայնը պահպանելու համար
st.html("""
<style>
  :root {
    --bg-sage: #dce7d8;
    --header-beige: #e6dec8;
    --card-cream: #f4f1ea;
    --sidebar-tan: #d8c8ae;
    --forest-green: #2c4c3b;
    --accent-green: #3e6b52;
    --sky-blue: #cde2eb;
    --text-dark: #1f2e25;
    --text-muted: #5a6b60;
    --border-color: #c5cfc0;
  }

  /* Streamlit-ի հիմնական ֆոնի և դաշտերի փոփոխում */
  .stApp {
    background-color: var(--bg-sage);
    color: var(--text-dark);
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  }
  
  header[data-testid="stHeader"] {
    display: none;
  }

  .block-container {
    padding-top: 0rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
    max-width: 1280px;
  }

  /* Վերնագիր (Header) */
  .custom-header {
    background-color: var(--header-beige);
    padding: 16px 32px;
    margin: 0 -2rem 28px -2rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid #d1c7ad;
    flex-wrap: wrap;
    gap: 12px;
  }

  .logo {
    font-weight: 800;
    font-size: 1.15rem;
    color: var(--forest-green);
    letter-spacing: 0.5px;
  }

  .nav-links {
    display: flex;
    align-items: center;
    gap: 24px;
  }

  .nav-links span {
    color: var(--text-dark);
    font-size: 0.9rem;
    font-weight: 600;
    cursor: pointer;
  }

  /* Վիճակագրության տուփ */
  .stats-box {
    background-color: var(--sky-blue);
    padding: 14px 28px;
    border-radius: 12px;
    display: flex;
    justify-content: space-around;
    gap: 24px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
  }

  .stat-item {
    text-align: center;
  }

  .stat-label {
    font-size: 0.72rem;
    font-weight: 700;
    color: var(--text-muted);
    text-transform: uppercase;
  }

  .stat-value {
    font-size: 1.4rem;
    font-weight: 800;
    color: var(--forest-green);
    margin-top: 2px;
  }

  /* Խնդիրների քարտեր */
  .issue-card {
    background-color: var(--card-cream);
    border-radius: 14px;
    padding: 20px;
    border: 1px solid var(--border-color);
    box-shadow: 0 4px 12px rgba(44, 76, 59, 0.06);
    margin-bottom: 10px;
  }

  .issue-header h3 {
    font-size: 1.15rem;
    color: var(--forest-green);
    font-weight: 700;
    margin: 0;
  }

  .issue-address {
    font-size: 0.9rem;
    color: var(--text-muted);
    margin-bottom: 14px;
  }

  .before-after {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-bottom: 16px;
  }

  .photo-box {
    position: relative;
    height: 170px;
    border-radius: 10px;
    overflow: hidden;
    background-color: #c2ccb8;
  }

  .photo-box img {
    width: 100%;
    height: 100%;
    object-fit: cover;
  }

  .badge {
    position: absolute;
    bottom: 8px;
    left: 8px;
    background-color: rgba(44, 76, 59, 0.85);
    color: #fff;
    font-size: 0.72rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 6px;
  }

  .issue-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    border-top: 1px solid #e0dcd1;
    padding-top: 12px;
  }

  .issue-meta {
    font-size: 0.82rem;
    color: var(--text-muted);
  }

  .issue-meta strong {
    color: var(--forest-green);
  }

  .solved-by {
    font-size: 0.75rem;
    font-weight: 700;
    color: var(--forest-green);
    text-align: right;
  }

  /* Աջ վահանակ՝ Մասնակիցներ */
  .participants-panel {
    background-color: var(--sidebar-tan);
    border-radius: 16px;
    padding: 24px;
    box-shadow: 0 6px 18px rgba(0,0,0,0.08);
  }

  .participants-panel h2 {
    font-size: 1.25rem;
    color: var(--text-dark);
    margin-bottom: 20px;
    font-weight: 800;
  }

  .participants-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 14px;
    margin-bottom: 22px;
  }

  .participant {
    text-align: center;
  }

  .avatar {
    width: 52px;
    height: 52px;
    border-radius: 50%;
    background-color: var(--card-cream);
    border: 2px solid var(--forest-green);
    margin: 0 auto 6px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    color: var(--forest-green);
    font-size: 1.05rem;
  }

  .p-name {
    font-size: 0.75rem;
    font-weight: 700;
    color: var(--text-dark);
  }

  .p-role {
    font-size: 0.65rem;
    color: #4f483b;
    text-transform: uppercase;
  }

  .total-participants {
    background-color: var(--sky-blue);
    color: var(--forest-green);
    text-align: center;
    padding: 12px;
    border-radius: 10px;
    font-weight: 800;
    font-size: 0.9rem;
  }

  /* Streamlit կոճակների ոճավորում */
  div.stButton > button {
    background-color: var(--forest-green);
    color: white;
    border: none;
    border-radius: 8px;
    font-size: 0.8rem;
    font-weight: 600;
    padding: 0.45rem 1rem;
    width: 100%;
  }
  div.stButton > button:hover {
    background-color: var(--accent-green);
    color: white;
  }
</style>
""")

# Մոդալ պատուհան պատմությունը դիտելու համար
@st.dialog("Հաջողված պատմություն")
def show_story_modal(issue):
    st.subheader(issue["title"])
    st.caption(f"📍 {issue['address']} | {issue['category']}")
    col1, col2 = st.columns(2)
    with col1:
        st.image(issue["before_img"], caption="ԱՌԱՋ", use_container_width=True)
    with col2:
        st.image(issue["after_img"], caption="ՀԵՏՈ", use_container_width=True)
    st.write(issue["story"])
    st.info(f"**{issue['solved_by']}** • Լուծվել է {issue['days']} օրում ({issue['solved_date']})")

# 1. Վերնագիր (Header)
st.markdown("""
<div class="custom-header">
  <div class="logo">ՄԵՐ ՀԱՄԱՅՆՔԸ՝ ՄԵՐ ԱՊԱԳԱՆ</div>
  <div class="nav-links">
    <span>Մեր Համայնքը</span>
    <span>Նոր Խնդիր</span>
    <span style="color: #2c4c3b; text-decoration: underline;">Լուծված Խնդիրներ</span>
    <span>Մեր Մասին</span>
  </div>
</div>
""", unsafe_allow_html=True)

# 2. Վերևի բաժին և վիճակագրություն
top_col1, top_col2 = st.columns([1.3, 1])

with top_col1:
    st.markdown("""
    <div>
      <h1 style="font-size: 2rem; color: #2c4c3b; font-weight: 800; margin-bottom: 4px;">ԼՈՒԾՎԱԾ ԽՆԴԻՐՆԵՐ</h1>
      <p style="font-size: 0.95rem; color: #5a6b60; font-weight: 600; letter-spacing: 1px;">ԱՐԴՅՈՒՆՔՆԵՐ ԵՎ ՀԱՋՈՂՎԱԾ ՊԱՏՄՈՒԹՅՈՒՆՆԵՐ</p>
    </div>
    """, unsafe_allow_html=True)

with top_col2:
    st.markdown("""
    <div class="stats-box">
      <div class="stat-item">
        <div class="stat-label">Լուծված խնդիրներ</div>
        <div class="stat-value">142</div>
      </div>
      <div class="stat-item">
        <div class="stat-label">Միջին ժամկետ</div>
        <div class="stat-value">9 օր</div>
      </div>
      <div class="stat-item">
        <div class="stat-label">Ներգրավված բնակիչներ</div>
        <div class="stat-value">530</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Որոնման դաշտ
search_query = st.text_input("🔍 Որոնել ըստ փողոցի, վերնագրի կամ կատեգորիայի...", placeholder="Օրինակ՝ Տերյան, Պուրակ, #ԲԱՐԵԿԱՐԳՈՒՄ")

# 3. Հիմնական ցանց (Ձախ մաս՝ Խնդիրներ, Աջ մաս՝ Մասնակիցներ)
left_col, right_col = st.columns([1.8, 1], gap="large")

with left_col:
    filtered_issues = [
        i for i in issues_data
        if search_query.lower() in i["title"].lower()
        or search_query.lower() in i["address"].lower()
        or search_query.lower() in i["category"].lower()
    ]

    if not filtered_issues:
        st.warning("Որոնման արդյունքներ չեն գտնվել։")

    for issue in filtered_issues:
        st.markdown(f"""
        <div class="issue-card">
          <div class="issue-header">
            <h3>{issue['title']}</h3>
            <div class="issue-address">{issue['address']}</div>
          </div>
          
          <div class="before-after">
            <div class="photo-box">
              <img src="{issue['before_img']}" alt="Առաջ">
              <span class="badge">ԱՌԱՋ</span>
            </div>
            <div class="photo-box">
              <img src="{issue['after_img']}" alt="Հետո">
              <span class="badge">ՀԵՏՈ</span>
            </div>
          </div>

          <div class="issue-footer">
            <div class="issue-meta">
              <div>Կատեգորիա՝ <strong>{issue['category']}</strong></div>
              <div>Հայտնվել է՝ {issue['reported_date']} | Լուծվել է՝ {issue['solved_date']} ({issue['days']} օր)</div>
            </div>
            <div class="solved-by">{issue['solved_by']}</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

        # Ինտերակտիվ կոճակ քարտի ներքևի աջ անկյունում
        _, btn_col = st.columns([2, 1])
        with btn_col:
            if st.button("ԴԻՏԵԼ ՊԱՏՄՈՒԹՅՈՒՆԸ", key=f"btn_{issue['id']}"):
                show_story_modal(issue)
        st.markdown("<div style='margin-bottom: 16px;'></div>", unsafe_allow_html=True)

with right_col:
    participants_html = ""
    for p in participants_data:
        participants_html += f"""
        <div class="participant">
          <div class="avatar">{p['initials']}</div>
          <div class="p-name">{p['name']}</div>
          <div class="p-role">{p['role']}</div>
        </div>
        """

    st.markdown(f"""
    <aside class="participants-panel">
      <h2>ՈՎՔԵՐ ԵՆ ՄԱՍՆԱԿՑԵԼ</h2>
      <div class="participants-grid">
        {participants_html}
      </div>
      <div class="total-participants">
        ԸՆԴՀԱՆՈՒՐ ԱԿՏԻՎ ՄԱՍՆԱԿԻՑՆԵՐ՝ 742
      </div>
    </aside>
    <div class="issue-card">
  <div class="issue-header">
    <div data-testid="stHeadingWithActionElements" class="st-emotion-cache-vx57vc epcrwu52"><h3 id="maqrvats-ye-v-kana-ch-apatvats-tarats-q" aria-labelledby=":r9:"><span data-heading-text="" class="st-emotion-cache-0 epcrwu53" id=":r9:">ՄԱՔՐՎԱԾ ԵՎ ԿԱՆԱՉԱՊԱՏՎԱԾ ՏԱՐԱԾՔ</span><span data-testid="stHeaderActionElements" class="st-emotion-cache-1i6bcf7 epcrwu54"><a href="#maqrvats-ye-v-kana-ch-apatvats-tarats-q" aria-label="Link to heading" class="st-emotion-cache-1kxutg5 epcrwu51"><svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 7h3a5 5 0 0 1 5 5 5 5 0 0 1-5 5h-3m-6 0H6a5 5 0 0 1-5-5 5 5 0 0 1 5-5h3"></path><line x1="8" y1="12" x2="16" y2="12"></line></svg></a></span></h3></div>
    <div class="issue-address">Կենտրոնական պուրակ</div>
  </div>
    <div class="video-box">
      <video src="v1.mp4">
    </div>
    <div class="video-box">
      <video src="v2.mp4">
      </div>
      <div class="video-box">
      <video src="v3.mp4">
    </div>
    <div class="video-box">
      <video src="v4.mp4">
  </div>
  </div>
  <div class="issue-footer">
    <div class="issue-meta">
      <div>Կատեգորիա <strong></strong></div>
      <div>Հայտնվել է 20.10.2026 | Լուծվել է 05.11.2026 (16 օր)</div>
    </div>
    <div class="solved-by">ԼՈՒԾՎԱԾ Է ԿԱՄԱՎՈՐՆԵՐԻ ՈՒԺԵՐՈՎ</div>
  </div>
</div>  
    

    
    """, unsafe_allow_html=True)
