import streamlit as st

st.set_page_config(page_title="Definições | AutoWorth", layout="wide")
st.title("Definições")
st.subheader("Como funciona a comparação atual")
st.write("A aplicação procura anúncios que guardaste com a mesma marca, modelo e país, ano até 3 anos de diferença e quilometragem até 50% de diferença.")
st.write("A mediana apresentada usa apenas esses registos locais. Não é uma cotação de mercado. Com menos de 3 referências, a aplicação assinala que a amostra é pequena.")
st.subheader("Funcionalidades planeadas")
st.write("Descodificação VIN, ligação externa à carVertical, importação de referências de mercado e comparação experimental entre avaliação baseada em regras e pontuação ponderada.")
