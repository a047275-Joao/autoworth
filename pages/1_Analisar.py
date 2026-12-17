import streamlit as st
from core.database import add_car, init_db
from core.validation import validate_car
from core.ui import apply_theme, page_header

st.set_page_config(page_title="Analisar | AutoWorth", layout="wide")
init_db()
apply_theme()
page_header("O TEU GARAGE", "Registar automóvel", "Guarda os dados do anúncio para rever opções e acompanhar a tua shortlist.")
with st.form("car_form"):
    left, right = st.columns(2)
    make = left.text_input("Marca")
    model = right.text_input("Modelo")
    year = left.number_input("Ano", min_value=1950, max_value=2050, value=2020)
    mileage = right.number_input("Quilometragem (km)", min_value=0, value=50000, step=1000)
    fuel = left.selectbox("Combustível", ["Gasolina", "Gasóleo", "Híbrido", "Elétrico", "Outro"])
    price = right.number_input("Preço pedido (€)", min_value=1.0, value=15000.0, step=500.0)
    country = left.selectbox("País do anúncio", ["Portugal", "Espanha", "França", "Alemanha", "Outro"])
    version = right.text_input("Versão / motorização (opcional)", placeholder="Ex.: 1.5 TSI DSG")
    notes = st.text_area("Notas do anúncio (opcional)", placeholder="Histórico, equipamento, danos declarados…")
    submitted = st.form_submit_button("Guardar automóvel")
if submitted:
    errors = validate_car(int(year), int(mileage), price, make, model)
    if errors:
        for error in errors:
            st.error(error)
    else:
        add_car(make.strip(), model.strip(), int(year), int(mileage), fuel, price, country, version.strip(), notes.strip())
        st.success("Automóvel guardado na base de dados local.")
        st.caption("Próximo passo: abre Comparar negócios para rever anúncios semelhantes do mesmo país.")
