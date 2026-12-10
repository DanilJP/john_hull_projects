import streamlit as st
from utils.projects import projects

st.set_page_config(page_title="Daniel Juliano | Quant Finance", page_icon="◈", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root { --ink:#102a43; --muted:#627d98; --teal:#087e8b; --line:#d9e2ec; --paper:#f4f7fa; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp { background:var(--paper); color:var(--ink); }
[data-testid="stSidebar"], [data-testid="stSidebarNav"], [data-testid="collapsedControl"] { display:none; }
[data-testid="stMainMenu"] { visibility:hidden; }
.block-container { max-width:1320px; padding:3.2rem 3rem 4rem; }
.eyebrow { color:var(--teal); text-transform:uppercase; letter-spacing:.16em; font-size:.73rem; font-weight:700; margin-bottom:14px; }
.hero { padding:2.7rem 3rem; border-radius:24px; color:white; background:linear-gradient(115deg,#102a43 0%,#163f5f 62%,#087e8b 140%); position:relative; overflow:hidden; box-shadow:0 18px 45px #102a4326; }
.hero:after { content:''; position:absolute; width:290px; height:290px; border:1px solid #ffffff20; border-radius:50%; right:-55px; top:-130px; box-shadow:0 0 0 36px #ffffff08,0 0 0 72px #ffffff06; }
.hero-kicker { font-size:.77rem; letter-spacing:.16em; text-transform:uppercase; color:#a8dadc; font-weight:700; }
.hero h1 { font-family:Manrope,sans-serif; font-size:clamp(2.5rem,5vw,4rem); letter-spacing:-.055em; line-height:1.08; margin:.6rem 0 .8rem; color:white; }
.hero p { color:#d9e8ef; font-size:1.05rem; max-width:680px; line-height:1.7; margin:0; }
.section-head { margin:2.8rem 0 1.25rem; }
.section-head h2 { font-family:Manrope,sans-serif; color:var(--ink); font-size:1.55rem; letter-spacing:-.035em; margin:0 0 .35rem; }
.section-head p { color:var(--muted); margin:0; }
.project-card { height:100%; min-height:410px; overflow:hidden; background:white; border:1px solid var(--line); border-radius:18px; box-shadow:0 5px 18px #102a4309; transition:transform .2s ease,box-shadow .2s ease; }
.project-card:hover { transform:translateY(-5px); box-shadow:0 18px 36px #102a4318; }
.theme-card { min-height:250px; padding:2rem; border-radius:20px; color:white; display:flex; flex-direction:column; justify-content:flex-end; box-shadow:0 12px 30px #102a4318; }
.theme-card h3 { color:white; font:700 1.7rem Manrope,sans-serif; margin:0 0 .5rem; }
.theme-card p { color:#e4eef4; font-size:.95rem; line-height:1.6; margin:0; max-width:440px; }
.project-card img { width:100%; height:178px; object-fit:cover; display:block; background:#d9e2ec; }
.project-body { padding:1.35rem 1.4rem 1rem; }
.project-no { color:var(--teal); font-size:.72rem; letter-spacing:.13em; font-weight:700; text-transform:uppercase; }
.project-title { color:var(--ink); font:700 1.16rem Manrope,sans-serif; margin:.45rem 0 .4rem; }
.project-sub { color:var(--muted); font-size:.82rem; min-height:2.5rem; line-height:1.5; }
.project-desc { color:#334e68; font-size:.9rem; line-height:1.65; min-height:4.3rem; }
.tag { display:inline-block; border:1px solid #c7e9e7; background:#effafa; color:#087e8b; border-radius:99px; padding:.28rem .65rem; font-size:.72rem; font-weight:600; margin:0 .3rem .3rem 0; }
.stButton>button { border:0!important; border-radius:10px!important; background:#087e8b!important; color:white!important; font-weight:700!important; min-height:2.8rem; transition:all .18s ease; }
.stButton>button:hover { background:#06636d!important; box-shadow:0 7px 18px #087e8b36!important; transform:translateY(-1px); }
.footer { margin-top:3rem; padding-top:1.2rem; border-top:1px solid var(--line); color:var(--muted); font-size:.8rem; }
@media(max-width:700px){ .block-container{padding:1.4rem 1rem 2rem}.hero{padding:2rem 1.5rem;border-radius:18px}.project-card{min-height:0}.project-sub,.project-desc{min-height:0} }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<section class="hero">
  <div class="hero-kicker">Portfólio · Finanças quantitativas</div>
  <h1>Daniel Juliano</h1>
  <p>Modelos, conceitos e ferramentas em ciência de dados e finanças. Escolha um tema para explorar os projetos.</p>
</section>
""", unsafe_allow_html=True)

themes = {
    "Ciência de Dados": {
        "description": "Dados, modelos estatísticos e aprendizado de máquina aplicados a problemas práticos.",
        "style": "background:linear-gradient(135deg,#087e8b,#164e63);",
    },
    "Finanças": {
        "description": "Derivativos, risco e estratégias quantitativas, incluindo estudos inspirados em John C. Hull.",
        "style": "background:linear-gradient(135deg,#163f5f,#102a43);",
    },
}

if "selected_theme" not in st.session_state:
    st.session_state.selected_theme = None

if st.session_state.selected_theme is None:
    st.markdown('<div class="section-head"><div class="eyebrow">Explore por tema</div><h2>Escolha uma área</h2><p>Os projetos aparecem depois que você seleciona um tema.</p></div>', unsafe_allow_html=True)
    theme_cols = st.columns(2, gap="large")
    for col, (theme, details) in zip(theme_cols, themes.items()):
        with col:
            st.markdown(f'<div class="theme-card" style="{details["style"]}"><h3>{theme}</h3><p>{details["description"]}</p></div>', unsafe_allow_html=True)
            st.write("")  # Add spacing between the card and the button
            if st.button(f"Ver projetos de {theme}  →", key=f"theme_{theme}", use_container_width=True):
                st.session_state.selected_theme = theme
                st.rerun()
else:
    selected_theme = st.session_state.selected_theme
    st.write("")  # Add spacing before the back button
    st.button("← Todos os temas", key="back_to_themes", on_click=lambda: st.session_state.update(selected_theme=None))
    st.markdown(f'<div class="section-head"><div class="eyebrow">{selected_theme}</div><h2>Projetos de {selected_theme}</h2></div>', unsafe_allow_html=True)
    theme_projects = [project for project in projects if project.get("theme") == selected_theme]

    for start in range(0, len(theme_projects), 3):
        row = theme_projects[start:start + 3]
        cols = st.columns(len(row), gap="large")
        for offset, (col, proj) in enumerate(zip(cols, row)):
            i = start + offset
            with col:
                st.markdown(f"""
        <article class="project-card">
          <img src="{proj['image']}" alt="{proj['title']}">
          <div class="project-body"><div class="project-no">Estudo {i+1:02d}</div>
          <div class="project-title">{proj['title']}</div>
          <div class="project-sub">{proj['subtitle']}</div>
          <p class="project-desc">{proj['short']}</p>
          {''.join(f'<span class="tag">{tag}</span>' for tag in proj['tags'])}</div>
        </article>
        """, unsafe_allow_html=True)
                if st.button("Explorar projeto  →", key=f"btn_{proj['id']}", use_container_width=True):
                    st.switch_page("pages/" + proj["file"])

st.markdown('<div class="footer">Daniel Juliano · Estudos em derivativos e risco</div>', unsafe_allow_html=True)
