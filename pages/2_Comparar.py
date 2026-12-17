import pandas as pd
import streamlit as st
from core.database import init_db, list_cars

st.set_page_config(page_title="Comparar | AutoWorth", layout="wide")
init_db()
st.title("Comparar negócios")
cars = list_cars()
if cars:
    frame = pd.DataFrame(cars, columns=["ID", "Marca", "Modelo", "Ano", "Quilometragem", "Combustível", "Preço (€)", "País", "Registado em"])
    st.dataframe(frame, use_container_width=True, hide_index=True)
else:
    st.info("Ainda não há automóveis registados.")
