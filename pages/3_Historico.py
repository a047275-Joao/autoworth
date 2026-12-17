import pandas as pd
import streamlit as st
from core.database import init_db, list_cars
from core.ui import apply_theme, page_header

st.set_page_config(page_title="Histórico | AutoWorth", layout="wide")
init_db()
apply_theme()
page_header("OS TEUS REGISTOS", "Histórico", "Revisita os carros guardados e compara as opções que estás a considerar.")
cars = list_cars()
if cars:
    frame = pd.DataFrame(cars, columns=["ID", "Marca", "Modelo", "Ano", "Quilometragem", "Combustível", "Preço (€)", "País", "Data", "Versão", "Notas"])
    st.dataframe(frame[["ID", "Marca", "Modelo", "Ano", "Quilometragem", "Combustível", "Preço (€)", "País", "Versão", "Notas", "Data"]], use_container_width=True, hide_index=True)
else:
    st.info("O histórico aparecerá aqui depois do primeiro registo.")
