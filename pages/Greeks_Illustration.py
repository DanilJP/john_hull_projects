import math

import numpy as np
import plotly.graph_objects as go
import streamlit as st

from utils.utils import css_utils

st.set_page_config(page_title="19.1 — As letras gregas", page_icon="Δ", layout="wide", initial_sidebar_state="collapsed")
css_utils("19.1 — Ilustração: As letras gregas")


def normal_cdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def normal_pdf(x):
    return math.exp(-0.5 * x * x) / math.sqrt(2 * math.pi)


def call_bsm(s, k, r, sigma, tau):
    d1 = (math.log(s / k) + (r + 0.5 * sigma**2) * tau) / (sigma * math.sqrt(tau))
    d2 = d1 - sigma * math.sqrt(tau)
    price = s * normal_cdf(d1) - k * math.exp(-r * tau) * normal_cdf(d2)
    delta = normal_cdf(d1)
    gamma = normal_pdf(d1) / (s * sigma * math.sqrt(tau))
    vega = s * normal_pdf(d1) * math.sqrt(tau)
    theta = -(s * normal_pdf(d1) * sigma) / (2 * math.sqrt(tau)) - r * k * math.exp(-r * tau) * normal_cdf(d2)
    return price, delta, gamma, vega, theta, d1, d2


st.markdown("""
<div class="section-card">
<div style="color:#087e8b;font-size:.75rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase">Hull · Capítulo 19 · Exemplo-base</div>
<p style="margin:.5rem 0 0">Uma instituição financeira vendeu por <b>$300.000</b> uma opção de compra europeia sobre 100.000 ações de uma empresa sem dividendos. O preço da ação é $49 e o exercício é $50. O objetivo é comparar o valor recebido com o valor teórico da posição e entender o risco que a instituição assumiu.</p>
</div>
""", unsafe_allow_html=True)

st.subheader("Dados do exemplo 19.1")
c1, c2, c3 = st.columns(3)
with c1:
    spot = st.number_input("Preço da ação S₀ ($)", min_value=0.01, value=49.0, step=1.0)
    strike = st.number_input("Preço de exercício K ($)", min_value=0.01, value=50.0, step=1.0)
with c2:
    rate_pct = st.number_input("Taxa livre de risco r (% a.a.)", value=5.0, step=0.5)
    vol_pct = st.number_input("Volatilidade σ (% a.a.)", min_value=0.1, value=20.0, step=1.0)
with c3:
    weeks = st.number_input("Prazo até vencimento (semanas)", min_value=1, value=20, step=1)
    contracts = st.number_input("Ações cobertas / opções vendidas", min_value=1, value=100000, step=10000)

st.caption("Retorno esperado da ação informado no livro: 13% a.a. Ele não entra na fórmula de Black–Scholes–Merton; no modelo, o preço depende de S₀, K, r, σ e T.")

r = rate_pct / 100
sigma = vol_pct / 100
t = weeks / 52
unit_price, delta, gamma, vega, theta, d1, d2 = call_bsm(spot, strike, r, sigma, t)
total_value = unit_price * contracts
received = 300000.0
short_delta_shares = -delta * contracts

st.subheader("Valor da posição e exposição")
k1, k2, k3, k4 = st.columns(4)
k1.metric("Call por ação", f"${unit_price:.2f}")
k2.metric("Valor teórico da posição", f"${total_value:,.0f}")
k3.metric("Prêmio recebido", f"${received:,.0f}")
k4.metric("Recebido acima do modelo", f"${received-total_value:,.0f}")

st.subheader("Como o modelo chega ao preço")
st.markdown("O preço da ação segue uma distribuição lognormal no modelo, e a call europeia sem dividendos é avaliada por:")
st.latex(r"c = S_0 N(d_1) - K e^{-rT}N(d_2)")
st.latex(r"d_1 = \frac{\ln(S_0/K)+(r+\sigma^2/2)T}{\sigma\sqrt{T}}, \qquad d_2=d_1-\sigma\sqrt{T}")
st.markdown("**Substituindo os dados do exemplo:**")
st.latex(fr"T = {weeks}/52 = {t:.4f}, \quad d_1 = {d1:.4f}, \quad d_2 = {d2:.4f}")
st.latex(fr"c = 49\,N({d1:.4f}) - 50e^{{-0.05\times0.3846}}N({d2:.4f}) \approx \${unit_price:.2f}")
st.markdown(fr"Para **{contracts:,.0f} opções**, o valor teórico é aproximadamente **${total_value:,.0f}**. A instituição recebeu **${received:,.0f}**, ou cerca de **${received-total_value:,.0f} acima** desse valor teórico. O valor real pode diferir ligeiramente de $240.000 por arredondamento do prazo e dos valores apresentados no livro.")

with st.expander("Ver as gregas da posição (continuação do capítulo)"):
    st.markdown("As gregas abaixo são calculadas para uma **call comprada**. Como a instituição vendeu as opções, sua exposição tem sinal oposto.")
    g1, g2, g3, g4 = st.columns(4)
    g1.metric("Delta", f"{delta:.4f}", help="Variação aproximada do preço da call para uma alta de $1 na ação.")
    g2.metric("Gamma", f"{gamma:.4f}", help="Variação aproximada do delta para uma alta de $1 na ação.")
    g3.metric("Vega / 1 p.p.", f"${vega/100:.4f}", help="Mudança no preço da opção para aumento de 1 ponto percentual na volatilidade.")
    g4.metric("Theta / dia", f"${theta/365:.4f}", help="Decaimento diário aproximado do valor temporal, mantendo o restante constante.")

    st.info(f"Como a instituição está **vendida** nas calls, seu delta inicial é **−{delta*contracts:,.0f} ações-equivalentes**. Um hedge delta neutro requer comprar aproximadamente **{delta*contracts:,.0f} ações**. Este hedge é local: gamma faz o delta mudar quando o preço da ação se move.")

    st.markdown("#### Como o delta muda com o preço da ação")
    spot_grid = np.linspace(max(spot * 0.65, 0.01), spot * 1.35, 120)
    delta_grid = [call_bsm(float(s), strike, r, sigma, t)[1] for s in spot_grid]
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=spot_grid, y=np.array(delta_grid) * contracts, mode="lines", name="Ações para hedge", line=dict(color="#087e8b", width=3), fill="tozeroy", fillcolor="rgba(8,126,139,.10)"))
    fig.add_vline(x=spot, line_dash="dash", line_color="#627d98", annotation_text=f"S₀ = ${spot:.2f}")
    fig.update_layout(template="plotly_white", height=380, margin=dict(l=15,r=15,t=20,b=15), xaxis_title="Preço da ação ($)", yaxis_title="Ações compradas para neutralizar delta", hovermode="x unified")
    st.plotly_chart(fig, use_container_width=True)

    st.caption("Convenções: r e σ com capitalização contínua; theta apresentado por dia corrido (θ anual / 365); vega apresentado por 1 ponto percentual de volatilidade. Gregas calculadas para a call comprada; a posição vendida tem sinais opostos.")
