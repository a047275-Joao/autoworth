import streamlit as st
from core.database import init_db, list_cars, list_reference_cars

st.set_page_config(page_title="AutoWorth", page_icon="🚘", layout="wide")
init_db()
st.title("AutoWorth")
st.caption("Avaliação e apoio à decisão na compra de automóveis usados")
cars = list_cars()
references = list_reference_cars()
a, b, c = st.columns(3)
a.metric("Veículos registados", len(cars))
b.metric("Referências disponíveis", len(references))
c.metric("Países", len({item.get("country") for item in references if item.get("country")}))
st.subheader("Avalia um preço")
st.write("Introduz marca, modelo, país e preço pedido em **Comparar negócios**. O AutoWorth procura opções semelhantes e explica como o preço se posiciona face às referências.")
st.warning("As referências atualmente incluídas são apenas demonstrativas, não anúncios reais nem preços verificados. Não as uses para uma decisão de compra.")
st.caption("O resultado depende da qualidade e quantidade de anúncios comparáveis. Não substitui inspeção mecânica nem verificação do histórico.")
