import numpy as np
import plotly.graph_objects as go
import streamlit as st

from utils.utils import css_utils

st.set_page_config(page_title="19.2 — Posições cobertas e a descoberto", page_icon="↗", layout="wide", initial_sidebar_state="collapsed")
css_utils("19.2 — Posições cobertas e a descoberto")

st.markdown("""
<div class="section-card">
<div style="color:#087e8b;font-size:.75rem;font-weight:700;letter-spacing:.14em;text-transform:uppercase">Hull · Capítulo 19 · Exemplo-base</div>
<p style="margin:.5rem 0 0">A instituição vendeu uma call europeia sobre 100.000 ações, recebeu <b>$300.000</b> e deve entregar ações por $50 cada se o comprador exercer. Compare duas escolhas simples: manter a opção descoberta ou comprar as ações para cobrir a posição.</p>
</div>
""", unsafe_allow_html=True)

st.subheader("Parâmetros da ilustração")
c1, c2, c3 = st.columns(3)
with c1:
    spot0 = st.number_input("Preço inicial da ação ($)", min_value=0.01, value=49.0, step=1.0)
    strike = st.number_input("Preço de exercício ($)", min_value=0.01, value=50.0, step=1.0)
with c2:
    shares = st.number_input("Ações / opções", min_value=1, value=100000, step=10000)
    premium = st.number_input("Prêmio recebido ($)", min_value=0.0, value=300000.0, step=10000.0)
with c3:
    theoretical = st.number_input("Custo teórico BSM ($)", min_value=0.0, value=240000.0, step=10000.0)
    final_price = st.number_input("Preço da ação em 20 semanas ($)", min_value=0.0, value=60.0, step=1.0)

call_payoff = max(final_price - strike, 0) * shares
naked_profit = premium - call_payoff
covered_profit = premium + shares * (min(final_price, strike) - spot0)

st.subheader("O que acontece no vencimento?")
a, b, c = st.columns(3)
a.metric("Preço final da ação", f"${final_price:.2f}")
b.metric("Pagamento da call", f"${call_payoff:,.0f}")
b.caption("Valor intrínseco × número de opções")
c.metric("Custo teórico médio (BSM)", f"${theoretical:,.0f}")

st.markdown("#### Resultado para a instituição (inclui o prêmio recebido)")
naked_col, covered_col = st.columns(2)
with naked_col:
    st.markdown("**A descoberto (naked)**")
    st.write("A instituição não compra ações antes do vencimento. Se houver exercício, paga o valor intrínseco da call.")
    st.metric("Resultado líquido no cenário", f"${naked_profit:,.0f}", delta=f"Pagamento da call: ${call_payoff:,.0f}", delta_color="inverse")
with covered_col:
    st.markdown("**Coberta (covered)**")
    st.write(f"A instituição compra {shares:,.0f} ações por ${spot0:.2f} quando vende a opção. O resultado inclui o ganho ou perda dessas ações e o prêmio recebido.")
    st.metric("Resultado líquido no cenário", f"${covered_profit:,.0f}", delta=f"Resultado das ações + prêmio", delta_color="normal")

prices = np.linspace(0, max(80, strike * 1.6), 201)
naked = premium - np.maximum(prices - strike, 0) * shares
covered = premium + (np.minimum(prices, strike) - spot0) * shares
fig = go.Figure()
fig.add_trace(go.Scatter(x=prices, y=naked, mode="lines", name="A descoberto", line=dict(color="#d1495b", width=3)))
fig.add_trace(go.Scatter(x=prices, y=covered, mode="lines", name="Coberta", line=dict(color="#087e8b", width=3)))
fig.add_hline(y=0, line_color="#627d98", line_width=1)
fig.add_vline(x=strike, line_dash="dash", line_color="#9fb3c8", annotation_text=f"K = ${strike:.0f}")
fig.add_vline(x=final_price, line_dash="dot", line_color="#486581", annotation_text=f"S_T = ${final_price:.2f}")
fig.update_layout(template="plotly_white", height=430, margin=dict(l=15,r=15,t=25,b=15), xaxis_title="Preço da ação no vencimento ($)", yaxis_title="Resultado líquido da instituição ($)", hovermode="x unified", legend=dict(orientation="h", y=1.12))
st.plotly_chart(fig, use_container_width=True)

st.subheader("Os cenários do livro")
scenario_rows = []
for s_final in (40.0, 60.0):
    exercise_value = max(s_final - strike, 0) * shares
    scenario_rows.append({
        "Preço final": f"${s_final:.0f}",
        "Pagamento da call": f"${exercise_value:,.0f}",
        "Resultado naked (com prêmio)": f"${premium - exercise_value:,.0f}",
        "Resultado covered (com prêmio)": f"${premium + shares * (min(s_final, strike) - spot0):,.0f}",
    })
st.table(scenario_rows)

st.info(f"A posição a descoberto perde força quando a ação sobe muito; a coberta perde quando a ação cai. Sob os pressupostos do modelo, o custo esperado da obrigação da call é próximo do valor BSM de **${theoretical:,.0f}**, mas em um vencimento específico o pagamento pode variar bastante. Para uma call, a obrigação no vencimento é max(Sₜ − K, 0) × número de opções.")
st.caption("A tabela de resultados inclui o prêmio de $300.000. Assim, no cenário de $40, a perda de $900.000 nas ações da posição coberta resulta em perda líquida de $600.000 após considerar o prêmio recebido.")
