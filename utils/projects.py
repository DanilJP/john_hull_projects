projects = [
    {
        "id": "p_greeks_191",
        "theme": "Finanças",
        "file": "Greeks_Illustration.py",
        "title": "19.1 - Ilustração: As letras gregas",
        "subtitle": "Black–Scholes–Merton · Call vendida · Hedge delta",
        "short": "Reproduz o exemplo do Hull: compare o prêmio recebido ao valor teórico e explore delta, gamma, theta, vega e o hedge de 100.000 calls.",
        "image": "https://images.unsplash.com/photo-1611974789855-9c2a0a7236a3?auto=format&fit=crop&w=1200&q=85",
        "tags": ["Capítulo 19", "Opções", "Gregas"],
    },
    {
        "id": "p_covered_192",
        "theme": "Finanças",
        "file": "Covered_and_Naked.py",
        "title": "19.2 - Posições cobertas e a descoberto",
        "subtitle": "Call vendida · Payoff · Risco de hedge",
        "short": "Compare a posição naked e a covered nos cenários de vencimento e veja como ambas podem se afastar do custo teórico de $240.000.",
        "image": "https://images.unsplash.com/photo-1611974789855-9c2a0a7236a3?auto=format&fit=crop&w=1200&q=85",
        "tags": ["Capítulo 19", "Hedge", "Payoff"],
    },
    {
        "id": "p_stop_loss_193",
        "theme": "Finanças",
        "file": "Stop_Loss_Hedge.py",
        "title": "19.3 - Estratégia de stop-loss",
        "subtitle": "Hedge discreto · Monte Carlo · Risco de trajetória",
        "short": "Simule o hedge que compra acima do strike e vende abaixo dele. Veja por que monitorar com mais frequência não elimina o risco do procedimento.",
        "image": "https://images.unsplash.com/photo-1642790106117-e829e14a795f?auto=format&fit=crop&w=1200&q=85",
        "tags": ["Capítulo 19", "Monte Carlo", "Hedge"],
    },
    {
        "id": "p1",
        "theme": "Finanças",
        "file": "Cross_Hedging.py",
        "title": "3.4 - Cross Hedging",
        "subtitle": "Derivativos · Hedge Ratio · Streamlit",
        "short": "Calcula h* (razão de hedge de variância mínima), N* (nº contratos) e visualiza variância vs h.",
        "image": "https://modernmoney.ca/wp-content/uploads/2023/10/shutterstock_2255652257-scaled.jpg",
        "tags": ["Derivativos", "Risk", "Finance"],
    },
    {
        "id": "p2",
        "theme": "Finanças",
        "file": "Rolling_Hedge.py",
        "title": "3.6 - Rolling Hedge",
        "subtitle": "Futuros · Rolagem · Liquidez & Fluxo de Caixa",
        "short": "Exemplo didático da rolagem de hedge em contratos futuros — P&L por roll e impacto de contango/backwardation.",
        "image": "https://www.gestio.com.br/wp-content/uploads/2022/10/importancia-do-fluxo-de-caixa-indice.jpg",
        "tags": ["Hedge", "Futuros", "Quant"]
    },
    {
        "id": "p_market_risk",
        "theme": "Finanças",
        "file": "Market_Price_of_Risk.py",
        "title": "28.1 - Market Price of Risk",
        "subtitle": "λ = (μ − r) / σ · Martingales & Measures",
        "short": "Exploração didática do preço de mercado do risco (λ), mundos real vs risk-neutral e implicações para derivativos.",
        "image": "https://www.toolshero.com/wp-content/uploads/2018/06/monte-carlo-simulation-toolshero.jpg",
        "tags": ["Quant", "Derivatives", "Risk"]
    },
    {
        "id": "p_linear_regression",
        "theme": "Ciência de Dados",
        "file": "Linear_Regression.py",
        "title": "1.1 - Regressão Linear",
        "subtitle": "Ciência de Dados · Machine Learning · Python",
        "short": "Explore como horas de estudo se relacionam com notas usando regressão linear, métricas e visualização interativa.",
        "image": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=1200&q=80",
        "tags": ["Ciência de Dados", "Regressão", "Scikit-learn"]
    },
    {
        "id": "p_regression_models",
        "theme": "Ciência de Dados",
        "file": "Regression_Models.py",
        "title": "1.2 - Laboratório de Modelos de Regressão",
        "subtitle": "Comparação · Regularização · Árvores · SVR",
        "short": "Compare modelos clássicos de regressão e classificação, explore suas métricas e entenda quando cada abordagem pode ser útil.",
        "image": "https://images.unsplash.com/photo-1509228468518-180dd4864904?auto=format&fit=crop&w=1200&q=80",
        "tags": ["Ciência de Dados", "Machine Learning", "Modelos"]
    }
    ]

projects.sort(key=lambda project: tuple(
    int(part) for part in project["title"].split(" - ", 1)[0].split(".")
))
