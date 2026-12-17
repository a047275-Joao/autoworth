import pandas as pd
import streamlit as st
from core.database import init_db, list_reference_cars
from core.auto_api import AutoAPIError, get_credentials, search_standvirtual
from core.validation import price_verdict
from core.ui import apply_theme, page_header

st.set_page_config(page_title="Comparar | AutoWorth", layout="wide")
init_db()
apply_theme()
page_header("ANÁLISE DE MERCADO · PORTUGAL", "Está bem comprado?", "Introduz os dados do carro e o preço pedido. Compara com anúncios semelhantes do Standvirtual.")
with st.form("price_analysis"):
    left, right = st.columns(2)
    make = left.text_input("Marca", placeholder="Ex.: Toyota")
    model = right.text_input("Modelo", placeholder="Ex.: Corolla")
    year = left.number_input("Ano", min_value=1950, max_value=2050, value=2020, step=1)
    mileage = right.number_input("Quilometragem (km)", min_value=0, value=50000, step=5000)
    fuel = left.selectbox("Combustível", ["Qualquer", "Gasolina", "Gasóleo", "Híbrido", "Plug-in híbrido", "Elétrico", "Outro"])
    country = right.selectbox("País do anúncio", ["Portugal", "Espanha", "França", "Alemanha"])
    price = left.number_input("Preço pedido (€)", min_value=1, value=20000, step=500)
    submitted = st.form_submit_button("Analisar preço", type="primary")

if submitted:
    if not make.strip() or not model.strip():
        st.error("Indica a marca e o modelo para procurar opções comparáveis.")
    else:
        access_name, api_key = get_credentials(st.secrets)
        live_error = None
        matches = []
        if access_name and api_key:
            try:
                matches = search_standvirtual(make, model, int(year), int(mileage), fuel, float(price),
                                              access_name=access_name, api_key=api_key)
            except AutoAPIError as exc:
                live_error = str(exc)
        else:
            live_error = "Auto-API ainda não configurada: adiciona a chave e o nome de acesso nas definições locais."

        references = list_reference_cars()
        make_key, model_key = make.strip().casefold(), model.strip().casefold()
        demo_matches = []
        for item in references:
            try:
                if item["country"].casefold() != country.casefold():
                    continue
                if item["make"].strip().casefold() != make_key or item["model"].strip().casefold() != model_key:
                    continue
                if abs(int(item["year"]) - int(year)) > 3:
                    continue
                if fuel != "Qualquer" and item["fuel"].casefold() != fuel.casefold():
                    continue
                if mileage and abs(int(item["mileage"]) - int(mileage)) / max(int(mileage), 1) > 0.5:
                    continue
                item["price"] = float(item["price"])
                item["year"] = int(item["year"])
                item["mileage"] = int(item["mileage"])
                demo_matches.append(item)
            except (KeyError, ValueError):
                continue
        st.subheader(f"Resultado para {make.strip()} {model.strip()}")
        if matches:
            median = float(pd.Series([item["price"] for item in matches]).median())
            verdict, explanation = price_verdict(float(price), median, len(matches))
            a, b, c = st.columns(3)
            a.metric("Preço pedido", f"{price:,.0f} €")
            b.metric("Mediana das referências", f"{median:,.0f} €")
            c.metric("Anúncios comparáveis", len(matches))
            st.subheader(verdict)
            st.write(explanation)
            if len(matches) < 3:
                st.warning("A amostra tem menos de 3 anúncios. O resultado é apenas indicativo.")
            frame = pd.DataFrame(matches)
            st.dataframe(frame[["make", "model", "version", "year", "mileage", "fuel", "price", "city", "source", "url"]].rename(columns={"make":"Marca", "model":"Modelo", "version":"Versão", "year":"Ano", "mileage":"Quilometragem", "fuel":"Combustível", "price":"Preço (€)", "city":"Localidade", "source":"Fonte", "url":"Anúncio"}), use_container_width=True, hide_index=True, column_config={"Anúncio": st.column_config.LinkColumn("Anúncio", display_text="Abrir")})
            st.caption("Os anúncios são referências indicativas; diferenças de estado, equipamento, histórico e localização podem alterar o valor.")
        else:
            st.warning("A Auto-API não devolveu anúncios comparáveis. Não é possível classificar o preço com rigor.")
            st.caption("Verifica a marca/modelo e as credenciais da API, ou tenta outra combinação de filtros.")
        if live_error:
            st.info(live_error)
            if demo_matches:
                st.caption("Encontrámos linhas demonstrativas locais, mas não as misturámos com anúncios reais nem as usámos para classificar o preço.")
else:
    st.info("Preenche os dados do carro para procurar anúncios do Standvirtual em Portugal e obter uma indicação sobre o preço.")
