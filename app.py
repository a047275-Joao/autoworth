import streamlit as st
from core.database import init_db, list_cars, list_reference_cars
from core.ui import apply_theme

st.set_page_config(page_title="AutoWorth", page_icon="🚘", layout="wide")
init_db()
apply_theme()
cars = list_cars()
references = list_reference_cars()
brand_icon, brand_text = st.columns([0.11, 0.89], vertical_alignment="center")
with brand_icon:
    st.image("assets/autoworth-mark.svg", width=64)
with brand_text:
    st.markdown('<div class="aw-brand"><div><div class="aw-brand-name">Auto<span>Worth</span></div><div class="aw-brand-caption">Smart vehicle insights</div></div></div>', unsafe_allow_html=True)
st.markdown('<div class="aw-hero"><span class="aw-tag">USED CAR INTELLIGENCE</span><h1>Compra melhor.<br>Compara com confiança.</h1><p>Analisa um anúncio de automóvel, encontra opções semelhantes em Portugal e percebe como o preço se posiciona.</p></div>', unsafe_allow_html=True)
a, b, c = st.columns(3)
a.metric("Veículos registados", len(cars))
b.metric("Referências disponíveis", len(references))
c.metric("Fonte integrada", "Standvirtual")
st.markdown('<div class="aw-eyebrow">O teu processo</div>', unsafe_allow_html=True)
st.subheader("Três passos até uma decisão mais informada")
cards = st.columns(3)
for col, number, title, copy in [
    (cards[0], "01 / INTRODUZ", "Descreve o carro", "Marca, modelo, ano, quilómetros e preço pedido."),
    (cards[1], "02 / COMPARA", "Vê opções reais", "Pesquisa anúncios semelhantes no Standvirtual."),
    (cards[2], "03 / DECIDE", "Percebe o preço", "Consulta a mediana, os anúncios e as diferenças."),
]:
    col.markdown(f'<div class="aw-card"><small>{number}</small><h3>{title}</h3><p>{copy}</p></div>', unsafe_allow_html=True)
st.write("")
st.warning("A ligação à Auto-API ainda precisa das tuas credenciais. As linhas de demonstração não são anúncios reais nem preços verificados.")
st.caption("As comparações são indicativas e não substituem inspeção mecânica ou verificação do histórico.")
