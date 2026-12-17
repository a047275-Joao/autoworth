import streamlit as st


def apply_theme():
    st.markdown("""
    <style>
      @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
      :root { --ink:#f1f1ef; --muted:#a2a4a7; --panel:#17191c; --panel2:#202328; --line:#34373c; --mint:#d6a85f; --mint2:#f0d7a4; }
      html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
      .stApp { background: radial-gradient(ellipse at 82% 0%, #29251f 0%, #1b1c1e 35%, #111214 78%); color:var(--ink); }
      [data-testid="stHeader"] { background:rgba(17,18,20,.78); }
      [data-testid="stSidebar"] { background:linear-gradient(180deg,#1b1c1f,#141518); border-right:1px solid var(--line); }
      [data-testid="stSidebarNav"] { padding-top:1.2rem; }
      [data-testid="stSidebarNav"] a { border-radius:12px; margin:.2rem .55rem; transition:all .18s ease; }
      [data-testid="stSidebarNav"] a:hover { background:#2c2a26; color:var(--mint2); }
      h1,h2,h3 { font-family:'Manrope',sans-serif!important; letter-spacing:-.035em!important; color:#f4f3f0!important; }
      h1 { font-size:2.55rem!important; font-weight:800!important; }
      h2 { font-size:1.5rem!important; font-weight:700!important; }
      p, label, [data-testid="stMarkdownContainer"] { color:#c9c8c4; }
      [data-testid="stMetric"] { background:linear-gradient(145deg,rgba(35,36,39,.96),rgba(24,25,28,.92)); border:1px solid var(--line); border-radius:16px; padding:1rem 1.15rem; box-shadow:0 12px 30px rgba(0,0,0,.18); }
      [data-testid="stMetricLabel"] { color:var(--muted)!important; }
      [data-testid="stMetricValue"] { color:var(--mint2)!important; font-family:'Manrope',sans-serif; font-weight:800; }
      [data-testid="stForm"] { background:rgba(26,27,30,.9); border:1px solid var(--line); border-radius:20px; padding:1.35rem; }
      [data-testid="stTextInput"] input, [data-testid="stNumberInput"] input, [data-testid="stTextArea"] textarea { background:#17181b!important; border:1px solid #44464b!important; border-radius:10px!important; color:var(--ink)!important; }
      [data-testid="stTextInput"] input:focus, [data-testid="stNumberInput"] input:focus, [data-testid="stTextArea"] textarea:focus { border-color:#c9954c!important; box-shadow:0 0 0 1px #c9954c!important; }
      [data-baseweb="select"] > div { background:#17181b; border-color:#44464b; border-radius:10px; }
      .stButton button, [data-testid="stFormSubmitButton"] button { border:1px solid #e0b872!important; border-radius:10px!important; background:linear-gradient(105deg,#c9944b,#e2bf7b)!important; color:#1b1710!important; font-weight:700!important; padding:.62rem 1.1rem!important; box-shadow:0 8px 22px rgba(201,148,75,.14); transition:transform .18s ease, box-shadow .18s ease; }
      .stButton button:hover, [data-testid="stFormSubmitButton"] button:hover { transform:translateY(-1px); box-shadow:0 12px 28px rgba(201,148,75,.24); }
      [data-testid="stAlert"] { border-radius:13px; }
      [data-testid="stDataFrame"] { border:1px solid var(--line); border-radius:14px; overflow:hidden; }
      hr { border-color:var(--line)!important; }
      .aw-eyebrow { color:var(--mint)!important; text-transform:uppercase; letter-spacing:.16em; font-size:.72rem; font-weight:700; margin-bottom:.65rem; }
      .aw-hero { background:linear-gradient(118deg,rgba(36,37,40,.98),rgba(24,25,28,.96) 58%,rgba(58,47,32,.92)); border:1px solid #514638; border-radius:22px; padding:2rem 2.2rem; margin:.4rem 0 1.5rem; box-shadow:0 24px 60px rgba(0,0,0,.24); }
      .aw-hero h1 { margin:.15rem 0 .45rem!important; font-size:2.8rem!important; }
      .aw-hero p { color:#c2c0ba; font-size:1.03rem; max-width:690px; margin-bottom:0; }
      .aw-tag { display:inline-block; padding:.35rem .7rem; border:1px solid #77613e; border-radius:999px; color:var(--mint2); background:rgba(214,168,95,.09); font-size:.78rem; font-weight:600; }
      .aw-card { background:linear-gradient(145deg,rgba(35,36,39,.96),rgba(23,24,27,.93)); border:1px solid var(--line); border-radius:16px; padding:1.1rem 1.2rem; min-height:120px; transition:transform .2s ease,border-color .2s ease; }
      .aw-card:hover { transform:translateY(-2px); border-color:#756142; }
      .aw-card small { color:var(--mint); letter-spacing:.08em; text-transform:uppercase; font-weight:700; }
      .aw-card h3 { font-size:1.05rem!important; margin:.45rem 0 .3rem!important; }
      .aw-card p { color:var(--muted); font-size:.9rem; margin:0; }
      .aw-brand { display:flex; align-items:center; gap:13px; margin:.1rem 0 1.2rem; }
      .aw-brand-name { color:#f3f1ec; font-family:'Manrope',sans-serif; font-size:1.55rem; font-weight:800; letter-spacing:-.055em; line-height:1; }
      .aw-brand-name span { color:var(--mint); }
      .aw-brand-caption { color:#9b9993; font-size:.69rem; letter-spacing:.14em; text-transform:uppercase; margin-top:5px; }
      .aw-hero { position:relative; overflow:hidden; }
      .aw-hero:after { content:'AW'; position:absolute; right:3%; top:-36%; font-family:'Manrope',sans-serif; font-size:14rem; font-weight:800; letter-spacing:-.12em; color:rgba(240,215,164,.035); pointer-events:none; }
      @media(max-width:700px){ .aw-hero{padding:1.35rem;border-radius:18px}.aw-hero h1{font-size:2.1rem!important} h1{font-size:2.05rem!important} }
    </style>
    """, unsafe_allow_html=True)


def page_header(kicker, title, description):
    st.markdown(f'<div class="aw-eyebrow">{kicker}</div>', unsafe_allow_html=True)
    st.title(title)
    st.caption(description)
