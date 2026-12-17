import streamlit as st


def apply_theme():
    st.markdown("""
    <style>
      @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
      :root { --ink:#e9f1f3; --muted:#91a5ad; --panel:#111f26; --panel2:#172a31; --line:#263c43; --mint:#82e0c3; --mint2:#b7f1df; }
      html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
      .stApp { background: radial-gradient(ellipse at 82% 0%, #173c3d 0%, #102127 31%, #0b151b 72%); color:var(--ink); }
      [data-testid="stHeader"] { background:rgba(11,21,27,.7); }
      [data-testid="stSidebar"] { background:linear-gradient(180deg,#101e24,#0c171c); border-right:1px solid var(--line); }
      [data-testid="stSidebarNav"] { padding-top:1.2rem; }
      [data-testid="stSidebarNav"] a { border-radius:12px; margin:.2rem .55rem; transition:all .18s ease; }
      [data-testid="stSidebarNav"] a:hover { background:#1b3338; color:var(--mint2); }
      h1,h2,h3 { font-family:'Manrope',sans-serif!important; letter-spacing:-.035em!important; color:#f2f8f7!important; }
      h1 { font-size:2.55rem!important; font-weight:800!important; }
      h2 { font-size:1.5rem!important; font-weight:700!important; }
      p, label, [data-testid="stMarkdownContainer"] { color:#c1d0d2; }
      [data-testid="stMetric"] { background:linear-gradient(145deg,rgba(23,42,49,.95),rgba(17,31,38,.85)); border:1px solid var(--line); border-radius:16px; padding:1rem 1.15rem; box-shadow:0 12px 30px rgba(0,0,0,.12); }
      [data-testid="stMetricLabel"] { color:var(--muted)!important; }
      [data-testid="stMetricValue"] { color:var(--mint2)!important; font-family:'Manrope',sans-serif; font-weight:800; }
      [data-testid="stForm"] { background:rgba(17,31,38,.82); border:1px solid var(--line); border-radius:20px; padding:1.35rem; }
      [data-testid="stTextInput"] input, [data-testid="stNumberInput"] input, [data-testid="stTextArea"] textarea { background:#0d1a20!important; border:1px solid #314950!important; border-radius:10px!important; color:var(--ink)!important; }
      [data-baseweb="select"] > div { background:#0d1a20; border-color:#314950; border-radius:10px; }
      .stButton button, [data-testid="stFormSubmitButton"] button { border:0!important; border-radius:11px!important; background:linear-gradient(100deg,#67cfad,#a3efd5)!important; color:#0a211d!important; font-weight:700!important; padding:.62rem 1.1rem!important; box-shadow:0 8px 22px rgba(103,207,173,.16); transition:transform .18s ease, box-shadow .18s ease; }
      .stButton button:hover, [data-testid="stFormSubmitButton"] button:hover { transform:translateY(-1px); box-shadow:0 12px 28px rgba(103,207,173,.25); }
      [data-testid="stAlert"] { border-radius:13px; }
      [data-testid="stDataFrame"] { border:1px solid var(--line); border-radius:14px; overflow:hidden; }
      hr { border-color:var(--line)!important; }
      .aw-eyebrow { color:var(--mint)!important; text-transform:uppercase; letter-spacing:.16em; font-size:.72rem; font-weight:700; margin-bottom:.65rem; }
      .aw-hero { background:linear-gradient(118deg,rgba(21,46,51,.98),rgba(14,29,36,.94) 56%,rgba(31,71,63,.88)); border:1px solid #35554e; border-radius:24px; padding:2rem 2.2rem; margin:.4rem 0 1.5rem; box-shadow:0 24px 60px rgba(0,0,0,.19); }
      .aw-hero h1 { margin:.15rem 0 .45rem!important; font-size:2.8rem!important; }
      .aw-hero p { color:#b6c8c8; font-size:1.03rem; max-width:690px; margin-bottom:0; }
      .aw-tag { display:inline-block; padding:.35rem .7rem; border:1px solid #41665c; border-radius:999px; color:var(--mint2); background:rgba(130,224,195,.08); font-size:.78rem; font-weight:600; }
      .aw-card { background:linear-gradient(145deg,rgba(23,42,49,.93),rgba(14,27,33,.88)); border:1px solid var(--line); border-radius:17px; padding:1.1rem 1.2rem; min-height:120px; }
      .aw-card small { color:var(--mint); letter-spacing:.08em; text-transform:uppercase; font-weight:700; }
      .aw-card h3 { font-size:1.05rem!important; margin:.45rem 0 .3rem!important; }
      .aw-card p { color:var(--muted); font-size:.9rem; margin:0; }
      .aw-brand { display:flex; align-items:center; gap:13px; margin:.1rem 0 1.2rem; }
      .aw-brand-name { color:#f1faf7; font-family:'Manrope',sans-serif; font-size:1.55rem; font-weight:800; letter-spacing:-.055em; line-height:1; }
      .aw-brand-name span { color:var(--mint); }
      .aw-brand-caption { color:#82989c; font-size:.69rem; letter-spacing:.14em; text-transform:uppercase; margin-top:5px; }
      .aw-hero { position:relative; overflow:hidden; }
      .aw-hero:after { content:'AW'; position:absolute; right:3%; top:-36%; font-family:'Manrope',sans-serif; font-size:14rem; font-weight:800; letter-spacing:-.12em; color:rgba(156,240,214,.035); pointer-events:none; }
      @media(max-width:700px){ .aw-hero{padding:1.35rem;border-radius:18px}.aw-hero h1{font-size:2.1rem!important} h1{font-size:2.05rem!important} }
    </style>
    """, unsafe_allow_html=True)


def page_header(kicker, title, description):
    st.markdown(f'<div class="aw-eyebrow">{kicker}</div>', unsafe_allow_html=True)
    st.title(title)
    st.caption(description)
