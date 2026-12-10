import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from utils.utils import css_utils

st.set_page_config(page_title="Regressão Linear", layout="wide", initial_sidebar_state="collapsed")
css_utils("Regressão Linear — Ciência de Dados")

st.title("Regressão Linear")
st.markdown(
    "Neste exemplo, vamos estimar a relação entre **horas de estudo** e **nota**. "
    "Os dados são sintéticos e servem apenas para demonstrar um fluxo simples de modelagem."
)

# Dados didáticos sintéticos: uma tendência linear com pequenas variações.
data = pd.DataFrame(
    {
        "Horas de estudo": [1, 2, 2.5, 3, 4, 4.5, 5, 6, 6.5, 7, 8, 9],
        "Nota": [48, 53, 58, 55, 62, 65, 68, 70, 76, 74, 83, 88],
    }
)

st.subheader("1. Dados")
col_data, col_controls = st.columns([1, 1])
with col_data:
    st.dataframe(data, use_container_width=True, hide_index=True)
with col_controls:
    study_hours = st.slider("Horas de estudo para estimar a nota", 1.0, 9.0, 5.5, 0.5)

X = data[["Horas de estudo"]]
y = data["Nota"]
model = LinearRegression().fit(X, y)
predictions = model.predict(X)
estimated_grade = float(model.predict(pd.DataFrame({"Horas de estudo": [study_hours]}))[0])

st.subheader("2. Ajuste do modelo")
metric_a, metric_b, metric_c = st.columns(3)
metric_a.metric("Inclinação", f"{model.coef_[0]:.2f}", help="Variação média estimada na nota por hora adicional de estudo.")
metric_b.metric("Intercepto", f"{model.intercept_:.2f}")
metric_c.metric("R²", f"{r2_score(y, predictions):.3f}")
st.latex(r"\widehat{\text{Nota}} = \text{intercepto} + \text{inclinação} \times \text{Horas de estudo}")
st.info(f"Com **{study_hours:.1f} horas** de estudo, o modelo estima uma nota de **{estimated_grade:.1f}**.")

line_x = np.linspace(X.min().iloc[0], X.max().iloc[0], 100)
line_y = model.predict(pd.DataFrame({"Horas de estudo": line_x}))
fig = go.Figure()
fig.add_trace(go.Scatter(x=X["Horas de estudo"], y=y, mode="markers", name="Observações", marker=dict(size=10, color="#4f46e5")))
fig.add_trace(go.Scatter(x=line_x, y=line_y, mode="lines", name="Linha ajustada", line=dict(color="#f97316", width=3)))
fig.add_trace(go.Scatter(x=[study_hours], y=[estimated_grade], mode="markers", name="Estimativa escolhida", marker=dict(size=13, color="#10b981", symbol="diamond")))
fig.update_layout(xaxis_title="Horas de estudo", yaxis_title="Nota", height=420, margin=dict(l=20, r=20, t=30, b=20), legend=dict(orientation="h"))
st.plotly_chart(fig, use_container_width=True)

st.subheader("3. Avaliação e interpretação")
mae = mean_absolute_error(y, predictions)
rmse = np.sqrt(mean_squared_error(y, predictions))
metric_d, metric_e = st.columns(2)
metric_d.metric("Erro absoluto médio (MAE)", f"{mae:.2f} pontos")
metric_e.metric("Raiz do erro quadrático médio (RMSE)", f"{rmse:.2f} pontos")
st.caption(
    "O R² descreve o ajuste nestes próprios dados. Para avaliar capacidade de previsão, "
    "seria necessário separar dados de treino e teste. A associação observada não prova causalidade."
)
