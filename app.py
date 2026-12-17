import streamlit as st
from core.database import init_db, list_cars

st.set_page_config(page_title="AutoWorth", page_icon="🚘", layout="wide")
init_db()
st.title("AutoWorth")
st.caption("Avaliação e apoio à decisão na compra de automóveis usados")
cars = list_cars()
a, b, c = st.columns(3)
a.metric("Veículos registados", len(cars))
b.metric("Mercados", "Portugal e Europa")
c.metric("Métodos de avaliação", "Em desenvolvimento")
st.subheader("Começar")
st.write("Regista um veículo pelo menu lateral. A base de dados local guarda os anúncios para consulta posterior.")
st.info("As avaliações serão indicativas e dependerão dos dados de referência disponíveis. Não substituem uma inspeção mecânica.")
