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
        "id": "p_polynomial",
        "theme": "Ciência de Dados",
        "file": "Polynomial_Regression.py",
        "title": "1.2 - Regressão Polinomial",
        "subtitle": "Curvas · Engenharia de atributos · Previsão",
        "short": "Modele uma resposta curva entre temperatura e produtividade e veja como o grau do polinômio altera o ajuste.",
        "image": "https://images.unsplash.com/photo-1500382017468-9049fed747ef?auto=format&fit=crop&w=1200&q=85",
        "tags": ["Ciência de Dados", "Não linearidade", "Scikit-learn"]
    },
    {
        "id": "p_ridge",
        "theme": "Ciência de Dados",
        "file": "Ridge_Regression.py",
        "title": "1.3 - Regressão Ridge",
        "subtitle": "Regularização L2 · Estabilidade · Colinearidade",
        "short": "Estime receita de campanhas com canais correlacionados e explore como a penalização L2 estabiliza os coeficientes.",
        "image": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&w=1200&q=85",
        "tags": ["Ridge", "Regularização", "Marketing"]
    },
    {
        "id": "p_lasso",
        "theme": "Ciência de Dados",
        "file": "Lasso_Regression.py",
        "title": "1.4 - Regressão Lasso",
        "subtitle": "Regularização L1 · Seleção de variáveis",
        "short": "Investigue quais canais de marketing ajudam a prever receita e como o Lasso pode zerar coeficientes pouco úteis.",
        "image": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?auto=format&fit=crop&w=1200&q=85",
        "tags": ["Lasso", "Feature Selection", "Marketing"]
    },
    {
        "id": "p_elastic_net",
        "theme": "Ciência de Dados",
        "file": "Elastic_Net_Regression.py",
        "title": "1.5 - Elastic Net",
        "subtitle": "Penalizações L1 + L2 · Variáveis correlacionadas",
        "short": "Combine seleção de variáveis e estabilidade para modelar campanhas com canais de mídia correlacionados.",
        "image": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?auto=format&fit=crop&w=1200&q=85",
        "tags": ["Elastic Net", "Regularização", "Marketing"]
    },
    {
        "id": "p_logistic",
        "theme": "Ciência de Dados",
        "file": "Logistic_Regression.py",
        "title": "1.6 - Regressão Logística",
        "subtitle": "Classificação · Probabilidades · Decisão",
        "short": "Estime risco de inadimplência com variáveis financeiras e ajuste o limiar usado para classificar clientes.",
        "image": "https://images.unsplash.com/photo-1554224155-6726b3ff858f?auto=format&fit=crop&w=1200&q=85",
        "tags": ["Classificação", "Probabilidade", "Crédito"]
    },
    {
        "id": "p_decision_tree",
        "theme": "Ciência de Dados",
        "file": "Decision_Tree_Regression.py",
        "title": "1.7 - Árvore de Decisão",
        "subtitle": "Regras · Segmentação · Interpretabilidade",
        "short": "Preveja atrasos de entrega usando regras em sequência e controle a profundidade da árvore.",
        "image": "https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=1200&q=85",
        "tags": ["Árvores", "Regras", "Logística"]
    },
    {
        "id": "p_random_forest",
        "theme": "Ciência de Dados",
        "file": "Random_Forest_Regression.py",
        "title": "1.8 - Random Forest",
        "subtitle": "Ensemble · Árvores · Importância de variáveis",
        "short": "Combine árvores para prever atrasos de entrega e explore o efeito do número de árvores no modelo.",
        "image": "https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=1200&q=85",
        "tags": ["Ensemble", "Random Forest", "Logística"]
    },
    {
        "id": "p_gradient_boosting",
        "theme": "Ciência de Dados",
        "file": "Gradient_Boosting_Regression.py",
        "title": "1.9 - Gradient Boosting",
        "subtitle": "Boosting · Aprendizado sequencial · Árvores",
        "short": "Veja como árvores pequenas corrigem erros em sequência para estimar o atraso de entregas.",
        "image": "https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=1200&q=85",
        "tags": ["Boosting", "Ensemble", "Logística"]
    },
    {
        "id": "p_svr",
        "theme": "Ciência de Dados",
        "file": "SVR_Regression.py",
        "title": "1.10 - Support Vector Regression",
        "subtitle": "Margem · Kernel RBF · Tolerância ao erro",
        "short": "Ajuste uma previsão não linear de atrasos com SVR e explore a tolerância ε e a complexidade C.",
        "image": "https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=1200&q=85",
        "tags": ["SVR", "Kernel", "Não linearidade"]
    },
    {
        "id": "p_quantile",
        "theme": "Ciência de Dados",
        "file": "Quantile_Regression.py",
        "title": "1.11 - Regressão Quantílica",
        "subtitle": "Percentis · Incerteza · Planejamento",
        "short": "Estime o percentil de atraso de entrega para planejar prazos mais conservadores que a previsão média.",
        "image": "https://images.unsplash.com/photo-1509228468518-180dd4864904?auto=format&fit=crop&w=1200&q=85",
        "tags": ["Quantis", "Planejamento", "Logística"]
    }
    ]

projects.sort(key=lambda project: tuple(
    int(part) for part in project["title"].split(" - ", 1)[0].split(".")
))
