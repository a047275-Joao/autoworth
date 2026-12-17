import streamlit as st
from core.auto_api import get_credentials
from core.ui import apply_theme, page_header

st.set_page_config(page_title="Definições | AutoWorth", layout="wide")
apply_theme()
page_header("PREFERÊNCIAS E FONTES", "Definições", "Consulta como é feita a análise e gere a ligação aos dados de anúncios.")
st.subheader("Como funciona a comparação atual")
st.write("A aplicação procura anúncios que guardaste com a mesma marca, modelo e país, ano até 3 anos de diferença e quilometragem até 50% de diferença.")
st.write("A mediana apresentada usa apenas esses registos locais. Não é uma cotação de mercado. Com menos de 3 referências, a aplicação assinala que a amostra é pequena.")
st.subheader("Funcionalidades planeadas")
st.write("Descodificação VIN, ligação externa à carVertical, importação de referências de mercado e comparação experimental entre avaliação baseada em regras e pontuação ponderada.")
st.subheader("Pesquisa Standvirtual")
access_name, api_key = get_credentials(st.secrets)
if access_name and api_key:
    st.success("Auto-API configurada. A pesquisa real fica disponível na página Comparar negócios.")
else:
    st.warning("A ligação está preparada, mas falta configurar as credenciais da Auto-API.")
st.markdown("No Streamlit local, cria `.streamlit/secrets.toml` com `AUTO_API_ACCESS_NAME = \"...\"` e `AUTO_API_KEY = \"...\"`. Em alojamento Streamlit, adiciona as mesmas chaves na secção Secrets. Podes também defini-las como variáveis de ambiente. Não coloques a chave no Git.")
st.caption("A utilização da Auto-API pode depender de um plano pago e de limites de consulta. Confirma o plano e os termos com o fornecedor antes de usar em produção.")
