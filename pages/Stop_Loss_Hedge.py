import math

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from utils.utils import css_utils

st.set_page_config(page_title="19.3 — Estratégia de stop-loss", page_icon="⇄", layout="wide", initial_sidebar_state="collapsed")
css_utils("19.3 — Estratégia de stop-loss")

st.markdown("""
<div class="section-card">
<div style="color:#087e8b;font-size:.75rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase">Hull · Capítulo 19 · Hedge dinâmico</div>
<p style="margin:.5rem 0 0">A regra parece simples: manter a call descoberta enquanto a ação está abaixo de K; comprar uma ação quando o preço passa para cima de K; vender quando volta para baixo. No vencimento, a instituição pretende ter a ação se a opção estiver dentro do dinheiro. A questão é quanto custa executar essa regra ao longo do caminho.</p>
</div>
""", unsafe_allow_html=True)

st.subheader("Parâmetros da opção")
c1, c2, c3, c4 = st.columns(4)
with c1:
    s0 = st.number_input("Preço inicial S₀ ($)", min_value=0.01, value=49.0, step=1.0)
with c2:
    strike = st.number_input("Strike K ($)", min_value=0.01, value=50.0, step=1.0)
with c3:
    sigma_pct = st.number_input("Volatilidade σ (% a.a.)", min_value=0.1, value=20.0, step=1.0)
with c4:
    rate_pct = st.number_input("Taxa livre de risco r (% a.a.)", value=5.0, step=0.5)

weeks = 20
T = weeks / 52
sigma = sigma_pct / 100
r = rate_pct / 100

st.markdown("#### Regra de negociação discreta")
st.markdown("A cada observação, a posição muda apenas se o preço cruzou o strike desde a observação anterior:")
st.latex(r"q_t=\begin{cases}1,&S_{t-\Delta t}<K\text{ e }S_t>K\\0,&S_{t-\Delta t}>K\text{ e }S_t<K\\q_{t-\Delta t},&\text{caso contrário}\end{cases}")
st.markdown("Uma compra ocorre ao preço observado depois do cruzamento; uma venda também. Portanto, os negócios não são executados exatamente em K.")

st.markdown("#### Figura 19.1 — Uma estratégia de stop-loss")
# Schematic path illustrating the textbook's sequence: buy, sell, buy, sell, buy, deliver.
times = np.array([0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30,
                  32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58, 60,
                  62, 64, 66, 68, 70, 72, 74, 76, 78, 80, 82, 84, 86, 88, 90,
                  92, 94, 96, 98, 100])
path = np.array([46.0, 46.5, 47.2, 46.6, 47.0, 49.3, 50.3, 51.2, 51.7, 52.4,
                 51.8, 52.2, 50.8, 51.1, 49.4, 48.7, 48.1, 49.0, 50.2, 50.8,
                 51.5, 51.7, 52.0, 52.3, 51.7, 52.1, 52.8, 51.8, 52.4, 50.8,
                 49.2, 48.3, 47.7, 47.3, 46.9, 46.7, 46.6, 46.5, 46.8, 47.4,
                 48.5, 49.1, 50.1, 50.9, 51.8, 51.5, 51.4, 52.4, 53.1, 53.0, 53.5])
event_times = [12, 28, 36, 60, 82, 100]
event_labels = ["Comprar", "Vender", "Comprar", "Vender", "Comprar", "Entregar"]
event_prices = [path[list(times).index(x)] for x in event_times]
fig_scheme = go.Figure()
fig_scheme.add_trace(go.Scatter(x=times, y=path, mode="lines", line=dict(color="#253746", width=2.5), name="Preço da ação S(t)"))
fig_scheme.add_hline(y=strike, line_dash="dash", line_color="#526777", annotation_text=f"K = ${strike:.2f}", annotation_position="top left")
fig_scheme.add_trace(go.Scatter(x=event_times, y=event_prices, mode="markers+text", text=event_labels, textposition=["bottom left", "bottom center", "bottom center", "bottom center", "bottom center", "bottom right"], marker=dict(size=8, color="#087e8b"), textfont=dict(size=11, color="#102a43"), name="Ações da estratégia"))
for index, x in enumerate(event_times, start=1):
    time_label = "T" if index == 6 else f"t{index}"
    fig_scheme.add_annotation(x=x, y=44.2, text=time_label, showarrow=False, font=dict(size=11, color="#334e68"))
fig_scheme.update_layout(template="plotly_white", height=410, margin=dict(l=15,r=20,t=15,b=25), xaxis=dict(title="Tempo, t", range=[0, 104], showgrid=False, zeroline=False, tickvals=[]), yaxis=dict(title="Preço da ação, S(t)", range=[43, 55], showgrid=False, zeroline=False, tickvals=[]), showlegend=False, hovermode=False)
st.plotly_chart(fig_scheme, use_container_width=True)
st.caption("Esquema ilustrativo, não uma trajetória simulada. O preço cruza K cinco vezes antes do vencimento; a instituição termina com a ação e a entrega se a call vencer dentro do dinheiro.")

# Black–Scholes–Merton call value for comparison, using the same assumptions.
d1 = (math.log(s0 / strike) + (r + 0.5 * sigma**2) * T) / (sigma * math.sqrt(T))
d2 = d1 - sigma * math.sqrt(T)
N = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
bsm_call = s0 * N(d1) - strike * math.exp(-r * T) * N(d2)

st.subheader("Simule a frequência de monitoramento")
c1, c2, c3 = st.columns(3)
with c1:
    dt_weeks = st.select_slider("Intervalo entre observações Δt (semanas)", options=[5.0, 4.0, 2.0, 1.0, 0.5, 0.25], value=1.0)
with c2:
    n_paths = st.select_slider("Caminhos Monte Carlo", options=[2000, 5000, 10000, 25000, 50000], value=10000)
with c3:
    seed = st.number_input("Semente aleatória", min_value=0, value=19, step=1)

if st.button("Simular hedge stop-loss", type="primary"):
    steps = round(weeks / dt_weeks)
    dt_years = T / steps
    rng = np.random.default_rng(int(seed))
    # Simulate under the risk-neutral measure, with exact GBM time steps.
    z = rng.standard_normal((n_paths, steps))
    log_returns = (r - 0.5 * sigma**2) * dt_years + sigma * math.sqrt(dt_years) * z
    paths = np.empty((n_paths, steps + 1), dtype=np.float32)
    paths[:, 0] = s0
    paths[:, 1:] = s0 * np.exp(np.cumsum(log_returns, axis=1))

    holdings = np.full(n_paths, 1 if s0 > strike else 0, dtype=np.int8)
    # Positive cash cost = purchases; sales create negative cash cost.
    cumulative_cost = np.full(n_paths, s0 if s0 > strike else 0.0)
    for step in range(1, steps + 1):
        previous = paths[:, step - 1]
        current = paths[:, step]
        buy = (holdings == 0) & (previous < strike) & (current > strike)
        sell = (holdings == 1) & (previous > strike) & (current < strike)
        cumulative_cost[buy] += current[buy]
        cumulative_cost[sell] -= current[sell]
        holdings[buy] = 1
        holdings[sell] = 0

    final_stock = paths[:, -1]
    exercised = final_stock > strike
    # Deliver a held share for K if the call finishes in the money.
    hedge_cost = cumulative_cost - holdings * strike * exercised
    metric = float(np.std(hedge_cost, ddof=1) / bsm_call)
    avg_cost = float(np.mean(hedge_cost))
    st.session_state["stop_loss_result"] = {
        "cost": hedge_cost,
        "metric": metric,
        "avg": avg_cost,
        "dt": dt_weeks,
        "paths": n_paths,
        "terminal": final_stock,
        "config": (s0, strike, sigma, r, dt_weeks, n_paths, int(seed)),
    }

result = st.session_state.get("stop_loss_result")
current_config = (s0, strike, sigma, r, dt_weeks, n_paths, int(seed))
if result and result["config"] != current_config:
    result = None
if result:
    st.subheader("Resultado da simulação")
    m1, m2, m3 = st.columns(3)
    m1.metric("Preço BSM da call", f"${bsm_call:.2f}")
    m2.metric("Custo médio simulado", f"${result['avg']:.2f}")
    m3.metric("Desempenho do hedge", f"{result['metric']:.2f}")
    st.caption("Desempenho = desvio padrão do custo de hedge ÷ preço BSM da opção. Valor próximo de zero indicaria um hedge mais estável. O custo cumulativo não inclui juros nem desconto, como na comparação da tabela do Hull.")

    fig = go.Figure(go.Histogram(x=result["cost"], nbinsx=55, marker_color="#087e8b", opacity=.82, name="Custo de hedge"))
    fig.add_vline(x=bsm_call, line_dash="dash", line_color="#d1495b", annotation_text=f"Preço BSM ${bsm_call:.2f}")
    fig.update_layout(template="plotly_white", height=390, margin=dict(l=15,r=15,t=20,b=15), xaxis_title="Custo do hedge por opção ($)", yaxis_title="Número de caminhos", bargap=.05)
    st.plotly_chart(fig, use_container_width=True)

    sample = result["cost"]
    st.write(f"Em {result['paths']:,} caminhos e Δt de {result['dt']:g} semana(s), os custos variaram de **${np.min(sample):.2f}** a **${np.max(sample):.2f}** por opção. O valor teórico de ${bsm_call:.2f} não garante que o custo em um caminho específico fique próximo dele.")
else:
    st.info(f"Com os parâmetros atuais, o preço de referência BSM é **${bsm_call:.2f} por opção**. Execute a simulação para observar a dispersão dos custos do hedge.")

st.subheader("Referência do livro")
reference = pd.DataFrame({
    "Δt (semanas)": [5, 4, 2, 1, 0.5, 0.25],
    "Desempenho do hedge (Hull)": [0.98, 0.93, 0.83, 0.79, 0.77, 0.70],
})
st.dataframe(reference, hide_index=True, use_container_width=True)
st.markdown("No experimento do livro, o desempenho permanece acima de 0,7 mesmo com intervalos cada vez menores. Negociar com mais frequência reduz o custo de cada cruzamento, mas aumenta o número esperado de negociações. A simulação Monte Carlo mostra por que essa estratégia não é um hedge eficaz.")
st.caption("A tabela do Hull usa um milhão de caminhos por intervalo. Esta aplicação usa uma quantidade configurável de caminhos para manter a simulação interativa; os resultados variam com a semente e o tamanho da amostra. O custo é calculado por opção, sem juros, desconto ou custos de transação.")
