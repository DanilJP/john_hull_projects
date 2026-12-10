"""Interactive, model-specific lessons used by the data science project pages."""

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import ElasticNet, Lasso, LogisticRegression, QuantileRegressor, Ridge
from sklearn.metrics import accuracy_score, mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor

from utils.utils import css_utils


LESSONS = {
    "polynomial": {
        "title": "Regressão Polinomial",
        "application": "Produtividade agrícola conforme a temperatura média. A resposta aumenta até uma faixa favorável e depois cai.",
        "intuition": "Criamos novas colunas com potências das variáveis (x², x³...). A regressão continua linear nos coeficientes, mas a curva já pode acompanhar padrões não lineares.",
        "math": r"\hat{y}=\beta_0+\beta_1x+\beta_2x^2+\cdots+\beta_dx^d",
        "limits": "Graus altos podem oscilar muito nas bordas e sobreajustar. Escala e grau precisam ser escolhidos apenas com validação, nunca olhando repetidamente o teste.",
        "code": "from sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import PolynomialFeatures\nfrom sklearn.linear_model import LinearRegression\n\nmodelo = make_pipeline(\n    PolynomialFeatures(degree=grau, include_bias=False),\n    LinearRegression()\n)\nmodelo.fit(X_treino, y_treino)\nprevisoes = modelo.predict(X_teste)",
    },
    "ridge": {
        "title": "Regressão Ridge",
        "application": "Previsão de receita de campanhas de marketing. Investimentos em canais de mídia podem se mover juntos, tornando os coeficientes instáveis.",
        "intuition": "Ridge minimiza o erro quadrático e soma uma penalidade proporcional ao quadrado dos coeficientes. Coeficientes encolhem, mas em geral não viram exatamente zero.",
        "math": r"\hat{\beta}=\arg\min_{\beta}\left[\sum_i(y_i-\beta_0-x_i^T\beta)^2+\alpha\sum_j\beta_j^2\right]",
        "limits": "A penalidade depende da escala das variáveis, então padronize os atributos. Ridge reduz instabilidade, mas não seleciona variáveis automaticamente.",
        "code": "from sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.linear_model import Ridge\n\nmodelo = make_pipeline(StandardScaler(), Ridge(alpha=alpha))\nmodelo.fit(X_treino, y_treino)\nprevisoes = modelo.predict(X_teste)",
    },
    "lasso": {
        "title": "Regressão Lasso",
        "application": "Previsão de receita de campanhas com vários canais. O objetivo didático é identificar canais que acrescentam sinal preditivo.",
        "intuition": "A penalidade soma os valores absolutos dos coeficientes. Essa geometria pode zerar coeficientes e produzir um modelo mais esparso.",
        "math": r"\hat{\beta}=\arg\min_{\beta}\left[\frac{1}{2n}\sum_i(y_i-\beta_0-x_i^T\beta)^2+\alpha\sum_j|\beta_j|\right]",
        "limits": "Com atributos muito correlacionados, Lasso pode escolher um deles de forma instável. A seleção não prova causalidade nem substitui conhecimento do problema.",
        "code": "from sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.linear_model import Lasso\n\nmodelo = make_pipeline(StandardScaler(), Lasso(alpha=alpha, max_iter=10000))\nmodelo.fit(X_treino, y_treino)\nprevisoes = modelo.predict(X_teste)",
    },
    "elastic": {
        "title": "Elastic Net",
        "application": "Previsão de receita quando canais de marketing são correlacionados. A mistura L1/L2 pode selecionar grupos de atributos relacionados com mais estabilidade.",
        "intuition": "Elastic Net combina a penalidade que zera coeficientes do Lasso com a penalidade de encolhimento do Ridge. l1_ratio controla o peso relativo das duas.",
        "math": r"\min_{\beta}\;\frac{1}{2n}\|y-X\beta\|_2^2+\alpha\left[\rho\|\beta\|_1+\frac{1-\rho}{2}\|\beta\|_2^2\right]",
        "limits": "Há dois hiperparâmetros para ajustar e é importante padronizar atributos. O melhor alpha e l1_ratio dependem dos dados e devem ser selecionados por validação cruzada.",
        "code": "from sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.linear_model import ElasticNet\n\nmodelo = make_pipeline(\n    StandardScaler(), ElasticNet(alpha=alpha, l1_ratio=l1_ratio)\n)\nmodelo.fit(X_treino, y_treino)\nprevisoes = modelo.predict(X_teste)",
    },
    "logistic": {
        "title": "Regressão Logística",
        "application": "Triagem de risco de inadimplência. O modelo estima a probabilidade de default a partir de endividamento e histórico de atraso.",
        "intuition": "Uma combinação linear dos atributos é transformada pela função sigmoide em probabilidade entre zero e um. Um limiar converte a probabilidade em uma classe.",
        "math": r"P(Y=1\mid x)=\sigma(\beta_0+x^T\beta)=\frac{1}{1+e^{-(\beta_0+x^T\beta)}}",
        "limits": "O limiar altera falsos positivos e falsos negativos. Acurácia pode esconder desempenho ruim em classes raras; avalie custos, recall, precisão, calibração e justiça do modelo.",
        "code": "from sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.linear_model import LogisticRegression\n\nmodelo = make_pipeline(StandardScaler(), LogisticRegression(C=C))\nmodelo.fit(X_treino, y_treino)\nprob_default = modelo.predict_proba(X_teste)[:, 1]\nclasse = (prob_default >= limiar).astype(int)",
    },
    "tree": {
        "title": "Árvore de Decisão",
        "application": "Estimativa de atraso de entregas usando distância, chuva, trânsito e peso do pacote. Cada caminho da árvore forma uma sequência de regras legíveis.",
        "intuition": "A cada nó, o algoritmo procura uma divisão que reduza a variabilidade dos valores alvo dentro dos grupos. As folhas preveem a média dos exemplos que chegaram até elas.",
        "math": r"\text{SSE}(t)=\sum_{i\in t}(y_i-\bar{y}_t)^2;\quad \Delta=\text{SSE}(t)-\text{SSE}(t_L)-\text{SSE}(t_R)",
        "limits": "Árvores profundas podem memorizar os dados e pequenas mudanças podem gerar outra árvore. Profundidade, tamanho mínimo das folhas e validação ajudam a controlar esse risco.",
        "code": "from sklearn.tree import DecisionTreeRegressor\n\nmodelo = DecisionTreeRegressor(max_depth=profundidade, random_state=42)\nmodelo.fit(X_treino, y_treino)\nprevisoes = modelo.predict(X_teste)",
    },
    "forest": {
        "title": "Random Forest",
        "application": "Estimativa de atraso de entregas com efeitos não lineares e interações entre trânsito, clima e distância.",
        "intuition": "Treina muitas árvores em amostras bootstrap e subconjuntos aleatórios de atributos. A média das previsões costuma reduzir a variância de uma árvore isolada.",
        "math": r"\hat{f}_{RF}(x)=\frac{1}{B}\sum_{b=1}^{B}T_b(x)",
        "limits": "Pode exigir mais memória e tempo, extrapola mal além da faixa observada e não é tão simples de interpretar quanto uma árvore pequena. Importância de atributos pode ser enviesada.",
        "code": "from sklearn.ensemble import RandomForestRegressor\n\nmodelo = RandomForestRegressor(\n    n_estimators=numero_arvores, min_samples_leaf=3, random_state=42\n)\nmodelo.fit(X_treino, y_treino)\nprevisoes = modelo.predict(X_teste)",
    },
    "boosting": {
        "title": "Gradient Boosting",
        "application": "Previsão de atrasos de entrega. Árvores pequenas entram em sequência para corrigir erros residuais do conjunto já construído.",
        "intuition": "Cada nova árvore aproxima o gradiente negativo da função de perda. learning_rate reduz a contribuição de cada etapa; mais etapas podem melhorar o ajuste e também sobreajustar.",
        "math": r"F_m(x)=F_{m-1}(x)+\eta h_m(x),\quad h_m\approx-\nabla_F\sum_i L(y_i,F(x_i))",
        "limits": "É sensível à combinação de profundidade, taxa de aprendizado e número de árvores. Ajuste com validação e acompanhe o custo computacional.",
        "code": "from sklearn.ensemble import GradientBoostingRegressor\n\nmodelo = GradientBoostingRegressor(\n    n_estimators=etapas, learning_rate=taxa, max_depth=2, random_state=42\n)\nmodelo.fit(X_treino, y_treino)\nprevisoes = modelo.predict(X_teste)",
    },
    "svr": {
        "title": "Support Vector Regression (SVR)",
        "application": "Previsão de atraso com fronteira suave e relações não lineares entre distância, tráfego e chuva.",
        "intuition": "SVR busca uma função relativamente plana e tolera erros dentro de uma margem ε. Com kernel RBF, similaridades entre pontos permitem representar curvas.",
        "math": r"\min_{w,b,\xi,\xi^*}\frac{1}{2}\|w\|^2+C\sum_i(\xi_i+\xi_i^*)\quad\text{sujeito a }|y_i-f(x_i)|\leq\epsilon+\xi_i",
        "limits": "A escala dos atributos é crucial. C, ε e parâmetros do kernel precisam de ajuste; o treinamento pode ficar caro em conjuntos muito grandes e previsões extrapoladas são frágeis.",
        "code": "from sklearn.pipeline import make_pipeline\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.svm import SVR\n\nmodelo = make_pipeline(StandardScaler(), SVR(C=C, epsilon=epsilon, kernel='rbf'))\nmodelo.fit(X_treino, y_treino)\nprevisoes = modelo.predict(X_teste)",
    },
    "quantile": {
        "title": "Regressão Quantílica",
        "application": "Planejamento logístico: estimar o percentil 90 do atraso ajuda a propor prazos que cobrem a maioria das entregas, em vez de apenas o atraso médio.",
        "intuition": "A perda pinball penaliza subestimações e superestimações de forma assimétrica. Para quantil 0,9, subestimar um atraso alto custa mais do que superestimar um atraso baixo.",
        "math": r"\rho_\tau(u)=u(\tau-\mathbb{1}[u<0]);\quad \hat{q}_\tau=\arg\min_q\sum_i\rho_\tau(y_i-q(x_i))",
        "limits": "Cada quantil é um modelo diferente e pode produzir cruzamento entre quantis. O quantil escolhido precisa corresponder à tolerância de risco da aplicação e ser validado por cobertura.",
        "code": "from sklearn.linear_model import QuantileRegressor\n\nmodelo = QuantileRegressor(quantile=quantil, alpha=0.05, solver='highs')\nmodelo.fit(X_treino, y_treino)\nlimite_de_atraso = modelo.predict(X_teste)\ncobertura = (y_teste <= limite_de_atraso).mean()",
    },
}


def _make_data(slug):
    rng = np.random.default_rng(24)
    n = 600
    if slug == "logistic":
        X = pd.DataFrame({
            "Endividamento (% renda)": rng.uniform(0.05, 0.95, n),
            "Atrasos anteriores": rng.poisson(0.8, n),
            "Utilização do crédito": rng.uniform(0.05, 1.0, n),
        })
        z = -3.1 + 2.5 * X.iloc[:, 0] + 0.75 * X.iloc[:, 1] + 1.0 * X.iloc[:, 2]
        p = 1 / (1 + np.exp(-z))
        y = rng.binomial(1, p)
        return X, y
    if slug == "polynomial":
        temp = rng.uniform(5, 40, n)
        X = pd.DataFrame({"Temperatura (°C)": temp})
        y = 86 - 0.105 * (temp - 23) ** 2 + rng.normal(0, 3.5, n)
        return X, y
    if slug in {"ridge", "lasso", "elastic"}:
        tv = rng.uniform(0, 100, n)
        radio = 0.72 * tv + rng.normal(0, 12, n)
        X = pd.DataFrame({"TV": tv, "Rádio": radio, "Busca": rng.uniform(0, 80, n), "Social": rng.uniform(0, 70, n), "Display": rng.uniform(0, 60, n)})
        y = 18 + 1.25 * tv + 0.25 * radio + 1.05 * X["Busca"] + rng.normal(0, 13, n)
        return X, y
    distance = rng.uniform(1, 100, n)
    rain = rng.uniform(0, 30, n)
    traffic = rng.uniform(0, 10, n)
    weight = rng.uniform(0.2, 30, n)
    X = pd.DataFrame({"Distância (km)": distance, "Chuva (mm)": rain, "Trânsito (0–10)": traffic, "Peso (kg)": weight})
    mean_delay = 0.08 * distance + 0.045 * rain + 0.23 * traffic + 0.015 * weight + 0.025 * np.maximum(distance - 55, 0) * traffic
    if slug == "quantile":
        # Heteroscedasticidade: viagens longas têm maior dispersão de atrasos.
        noise = rng.normal(0, 0.25 + 0.018 * distance, n)
    else:
        noise = rng.normal(0, 1.2, n)
    return X, np.maximum(0, mean_delay + noise)


def _build_model(slug, value, extra):
    if slug == "polynomial":
        return make_pipeline(PolynomialFeatures(degree=value, include_bias=False), StandardScaler(), Ridge(alpha=0.1))
    if slug == "ridge":
        return make_pipeline(StandardScaler(), Ridge(alpha=value))
    if slug == "lasso":
        return make_pipeline(StandardScaler(), Lasso(alpha=value, max_iter=10000))
    if slug == "elastic":
        return make_pipeline(StandardScaler(), ElasticNet(alpha=value, l1_ratio=extra, max_iter=10000))
    if slug == "logistic":
        return make_pipeline(StandardScaler(), LogisticRegression(C=value, max_iter=1000))
    if slug == "tree":
        return DecisionTreeRegressor(max_depth=value, min_samples_leaf=5, random_state=42)
    if slug == "forest":
        return RandomForestRegressor(n_estimators=value, min_samples_leaf=4, random_state=42, n_jobs=-1)
    if slug == "boosting":
        return GradientBoostingRegressor(n_estimators=value, learning_rate=0.05, max_depth=2, random_state=42)
    if slug == "svr":
        return make_pipeline(StandardScaler(), SVR(C=value, epsilon=extra, kernel="rbf"))
    return QuantileRegressor(quantile=value, alpha=0.02, solver="highs")


def show_lesson(slug):
    lesson = LESSONS[slug]
    st.set_page_config(page_title=lesson["title"], layout="wide", initial_sidebar_state="collapsed")
    css_utils(lesson["title"])
    st.title(lesson["title"])
    st.markdown(f"**Aplicação prática:** {lesson['application']}")
    st.markdown("### Como funciona")
    st.write(lesson["intuition"])
    st.latex(lesson["math"])

    st.markdown("### Experimente")
    if slug == "polynomial":
        value = st.slider("Grau do polinômio", 1, 12, 2)
        extra = None
    elif slug in {"ridge", "lasso", "elastic"}:
        value = st.slider("Força da regularização (α)", 0.001, 5.0, 0.2, 0.001, format="%.3f")
        extra = st.slider("Mistura L1 (l1_ratio)", 0.0, 1.0, 0.5) if slug == "elastic" else None
    elif slug == "logistic":
        value = st.slider("Regularização (C)", 0.05, 5.0, 1.0, 0.05)
        extra = st.slider("Limiar de classificação", 0.1, 0.9, 0.5, 0.05)
    elif slug == "tree":
        value = st.slider("Profundidade máxima", 1, 12, 4)
        extra = None
    elif slug == "forest":
        value = st.slider("Número de árvores", 10, 300, 100, 10)
        extra = None
    elif slug == "boosting":
        value = st.slider("Número de etapas", 20, 300, 100, 10)
        extra = None
    elif slug == "svr":
        value = st.slider("C: penalidade por erro", 0.1, 30.0, 5.0, 0.1)
        extra = st.slider("ε: margem de tolerância", 0.05, 2.0, 0.3, 0.05)
    else:
        value = st.slider("Quantil alvo (τ)", 0.1, 0.9, 0.9, 0.05)
        extra = None

    X, y = _make_data(slug)
    stratify = y if slug == "logistic" else None
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=stratify)
    preview = X.head(6).copy()
    preview["Alvo"] = np.asarray(y)[:6]
    with st.expander("Ver uma amostra dos dados usados"):
        st.dataframe(preview, use_container_width=True, hide_index=True)
    model = _build_model(slug, value, extra)
    model.fit(X_train, y_train)

    if slug == "polynomial":
        scaler = model.named_steps["standardscaler"]
        ridge = model.named_steps["ridge"]
        beta = ridge.coef_ / scaler.scale_
        intercept = float(ridge.intercept_ - np.sum(ridge.coef_ * scaler.mean_ / scaler.scale_))
        equation = f"\\widehat{{y}} = {intercept:.3f}"
        for power, coefficient in enumerate(beta, start=1):
            sign = "+" if coefficient >= 0 else "-"
            term = "x" if power == 1 else f"x^{{{power}}}"
            equation += f" {sign} {abs(coefficient):.3f}{term}"
        st.markdown("### Equação polinomial estimada")
        st.latex(equation)
        st.caption(f"x é a temperatura em °C; ŷ é a produtividade estimada. Os coeficientes foram convertidos para a escala original de temperatura. O ajuste atual usa grau {value}.")

    st.markdown("### Resultado no conjunto de teste")
    predictions = model.predict(X_test)
    if slug == "logistic":
        probabilities = model.predict_proba(X_test)[:, 1]
        classes = (probabilities >= extra).astype(int)
        accuracy = accuracy_score(y_test, classes)
        precision = ((classes == 1) & (y_test == 1)).sum() / max((classes == 1).sum(), 1)
        recall = ((classes == 1) & (y_test == 1)).sum() / max((y_test == 1).sum(), 1)
        c1, c2, c3 = st.columns(3)
        c1.metric("Acurácia", f"{accuracy:.1%}")
        c2.metric("Precisão", f"{precision:.1%}")
        c3.metric("Recall", f"{recall:.1%}")
        fig = go.Figure()
        fig.add_trace(go.Histogram(x=probabilities[y_test == 0], name="Sem default", opacity=0.65, marker_color="#087e8b"))
        fig.add_trace(go.Histogram(x=probabilities[y_test == 1], name="Default", opacity=0.65, marker_color="#f97316"))
        fig.add_vline(x=extra, line_dash="dash", line_color="#102a43", annotation_text=f"Limiar {extra:.2f}")
        fig.update_layout(barmode="overlay", xaxis_title="Probabilidade prevista de default", yaxis_title="Contagem", height=380)
    else:
        mae = mean_absolute_error(y_test, predictions)
        rmse = np.sqrt(mean_squared_error(y_test, predictions))
        r2 = r2_score(y_test, predictions)
        c1, c2, c3 = st.columns(3)
        c1.metric("MAE", f"{mae:.2f}", help="Média de |real − previsto|. Está em pontos de produtividade; menor indica erros absolutos menores.")
        c2.metric("RMSE", f"{rmse:.2f}", help="Raiz da média dos erros ao quadrado. Está em pontos e dá mais peso a erros grandes; menor costuma ser melhor.")
        c3.metric("R²", f"{r2:.3f}", help="1 é ajuste perfeito; 0 equivale a prever a média; abaixo de 0 é pior que essa referência.")
        fig = go.Figure()
        if slug == "polynomial":
            x_name = X.columns[0]
            grid = pd.DataFrame({x_name: np.linspace(float(X[x_name].min()), float(X[x_name].max()), 250)})
            curve = model.predict(grid)
            fig.add_trace(go.Scatter(x=X_test[x_name], y=y_test, mode="markers", name="Observações de teste", marker=dict(color="#087e8b", size=8, opacity=0.72)))
            fig.add_trace(go.Scatter(x=grid[x_name], y=curve, mode="lines", name=f"Polinômio de grau {value}", line=dict(color="#f97316", width=3)))
            fig.update_layout(title="Temperatura e produtividade: curva polinomial ajustada", xaxis_title=x_name, yaxis_title="Produtividade estimada", height=420)
        else:
            fig.add_trace(go.Scatter(x=y_test, y=predictions, mode="markers", name="Previsões", marker=dict(color="#087e8b", size=8, opacity=0.72)))
            low, high = float(min(y_test.min(), predictions.min())), float(max(y_test.max(), predictions.max()))
            fig.add_trace(go.Scatter(x=[low, high], y=[low, high], mode="lines", name="Ajuste perfeito", line=dict(color="#f97316", dash="dash")))
            fig.update_layout(xaxis_title="Valor real", yaxis_title="Valor previsto", height=400)
        if slug == "polynomial":
            with st.expander("O que significam estas métricas e como são calculadas?"):
                st.markdown("As métricas comparam as notas de produtividade reais (`y`) com as previsões (`ŷ`) **somente nas observações de teste**, que não foram usadas para ajustar o modelo.")
                st.markdown("**MAE — erro absoluto médio:** média da distância entre cada valor real e previsto. Fica na mesma unidade do alvo (aqui, pontos de produtividade); por exemplo, MAE 3 significa erro típico absoluto de cerca de 3 pontos. Menor é melhor.\n\n\\[MAE = \\frac{1}{n}\\sum_{i=1}^{n}|y_i-\\hat{y}_i|\\]")
                st.markdown("**RMSE — raiz do erro quadrático médio:** calcula a média dos erros ao quadrado e tira a raiz. Também fica em pontos de produtividade, mas erros grandes pesam mais do que no MAE. Menor é melhor.\n\n\\[RMSE = \\sqrt{\\frac{1}{n}\\sum_{i=1}^{n}(y_i-\\hat{y}_i)^2}\\]")
                st.markdown("**R² — coeficiente de determinação:** compara o erro do modelo com a variação dos dados em torno da média. R² = 1 indica previsões perfeitas; R² = 0 equivale a prever sempre a média; R² negativo significa que o modelo foi pior do que essa referência.\n\n\\[R^2 = 1 - \\frac{\\sum_i(y_i-\\hat{y}_i)^2}{\\sum_i(y_i-\\bar{y})^2}\\]")
                st.caption("Nenhuma métrica sozinha prova que o modelo generaliza. O conjunto de teste é uma estimativa; em aplicações reais, também use validação cruzada e confira os resíduos.")
        if slug == "quantile":
            coverage = float(np.mean(y_test <= predictions))
            st.metric("Cobertura observada", f"{coverage:.1%}", help="Fração dos valores reais abaixo do quantil previsto; compare com o quantil escolhido.")
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Código Python")
    st.caption("O exemplo mostra a preparação do treino/teste e o núcleo do estimador. Em um projeto, X contém os atributos e y o alvo que você quer prever.")
    split_code = "from sklearn.model_selection import train_test_split\n\n# X: tabela de atributos; y: variável alvo\nX_treino, X_teste, y_treino, y_teste = train_test_split(\n    X, y, test_size=0.25, random_state=42" + (", stratify=y" if slug == "logistic" else "") + "\n)\n\n"
    st.code(split_code + lesson["code"], language="python")
    st.markdown("### Limitações e cuidados")
    st.write(lesson["limits"])
    st.caption("Os dados deste exercício são sintéticos. Em projetos reais, valide com dados representativos, compare com uma linha de base e monitore mudanças ao longo do tempo.")
