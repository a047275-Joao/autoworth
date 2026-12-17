import pandas as pd
import streamlit as st
from core.database import init_db, list_cars
from core.validation import comparable_cars

st.set_page_config(page_title="Comparar | AutoWorth", layout="wide")
init_db()
st.title("Comparar negócios")
st.caption("Compara os teus próprios registos. A análise não usa anúncios externos nem representa uma cotação de mercado.")
cars = list_cars()
if cars:
    options = {f"{car[1]} {car[2]} · {car[3]} · {car[6]:,.0f} € · {car[7]} · registo #{car[0]}": car for car in cars}
    selected_label = st.selectbox("Escolhe o anúncio a analisar", list(options))
    selected = options[selected_label]
    matches = comparable_cars(selected, cars)
    st.subheader(f"{selected[1]} {selected[2]} · {selected[3]}")
    a, b, c = st.columns(3)
    a.metric("Preço anunciado", f"{selected[6]:,.0f} €")
    b.metric("País", selected[7])
    c.metric("Referências semelhantes", len(matches))
    if matches:
        frame = pd.DataFrame(matches, columns=["ID", "Marca", "Modelo", "Ano", "Quilometragem", "Combustível", "Preço (€)", "País", "Registado em", "Versão", "Notas"])
        median = float(frame["Preço (€)"].median())
        delta = selected[6] - median
        st.metric("Mediana dos teus anúncios semelhantes", f"{median:,.0f} €", f"{delta:+,.0f} € face à mediana", delta_color="inverse")
        st.caption("Correspondência: mesma marca, modelo e país; diferença máxima de 3 anos e 50% na quilometragem. A mediana usa apenas anúncios que registaste.")
        st.dataframe(frame[["Marca", "Modelo", "Ano", "Quilometragem", "Combustível", "Preço (€)", "País", "Versão"]], use_container_width=True, hide_index=True)
        if len(matches) < 3:
            st.warning("Há menos de 3 referências. Usa esta comparação apenas como indicação inicial; a amostra é pequena.")
    else:
        st.info("Ainda não tens anúncios suficientemente semelhantes para comparar. Regista outra opção da mesma marca, modelo e país, com ano e quilometragem próximos.")
    st.divider()
    st.subheader("Todos os anúncios guardados")
    frame = pd.DataFrame(cars, columns=["ID", "Marca", "Modelo", "Ano", "Quilometragem", "Combustível", "Preço (€)", "País", "Registado em", "Versão", "Notas"])
    st.dataframe(frame[["ID", "Marca", "Modelo", "Ano", "Quilometragem", "Combustível", "Preço (€)", "País", "Versão"]], use_container_width=True, hide_index=True)
else:
    st.info("Ainda não há anúncios guardados. Regista pelo menos dois automóveis para começar uma comparação.")
