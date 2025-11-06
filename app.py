import streamlit as st
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="Diagnóstico de Mora", layout="centered")

st.title("🧮 Diagnóstico de Mora")
st.write("Calculadora de probabilidad de recuperación de crédito según perfil del deudor.")

# --- Entradas del usuario ---
trabaja = st.selectbox("¿Tiene ingresos registrados?", ["Sí", "No"])
tipo_empleo = st.selectbox("Si trabaja, ¿es empleado público o privado?", ["Público", "Privado", "No aplica"])
antiguedad = st.selectbox("Antigüedad laboral", ["Mayor a 2 años", "Menor a 2 años", "No aplica"])
cliente_nuevo = st.selectbox("¿Es cliente nuevo?", ["Sí", "No"])
residencia = st.selectbox("Lugar de residencia", ["Córdoba Capital", "Interior"])
tel_cliente = st.selectbox("¿Tenemos teléfono del cliente?", ["Sí", "No"])
datos_familiares = st.selectbox("¿Tenemos datos de familiares?", ["Sí", "No"])
documental = st.selectbox("¿Hay documental firmada?", ["Sí", "No"])
juicios_previos = st.selectbox("¿Tiene juicios previos?", ["Sí", "No"])

# --- Asignación de puntajes ---
puntaje = 0

if trabaja == "Sí":
    puntaje += 5
    if tipo_empleo == "Público":
        puntaje += 5
    elif tipo_empleo == "Privado":
        puntaje += 0
else:
    puntaje += -5

if trabaja == "Sí":
    if antiguedad == "Mayor a 2 años":
        puntaje += 5
    elif antiguedad == "Menor a 2 años":
        puntaje += 0

puntaje += 10 if antiguedad == "Mayor a 2 años" else 5
puntaje += -5 if cliente_nuevo == "Si" else 5
puntaje += 10 if residencia == "Córdoba Capital" else 0
puntaje += 5 if tel_cliente == "Sí" else -5
puntaje += 5 if datos_familiares == "Sí" else -5
puntaje += 30 if documental == "Sí" else -30
puntaje += -5 if juicios_previos == "Sí" else 0

# Normalizar entre 0 y 100
indice = max(0, min(100, puntaje))

# --- Resultado ---
st.subheader("Resultado del diagnóstico")
st.metric("Índice de recuperabilidad (%)", f"{indice:.0f}")

# --- Gráfico ---
fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=indice,
    title={'text': "Probabilidad de cobro rápido"},
    gauge={
        'axis': {'range': [0, 100]},
        'bar': {'color': "darkblue"},
        'steps': [
            {'range': [0, 40], 'color': "red"},
            {'range': [40, 70], 'color': "yellow"},
            {'range': [70, 100], 'color': "green"}
        ],
    }
))
st.plotly_chart(fig, use_container_width=True)
