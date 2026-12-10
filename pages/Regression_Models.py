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

st.set_page_config(page_title="Laboratório de Modelos", layout="wide", initial_sidebar_state="collapsed")
css_utils("Laboratório de Modelos de Regressão")

st.title("Laboratório de Modelos de Regressão")
st.markdown(
    "Compare modelos em um conjunto didático sintético. Cada opção mostra uma previsão "
    "e métricas calculadas em dados de teste. Os resultados servem para aprendizagem, não para decisões reais."
)

descriptions = {
    "Regressão logística": "Classifica observações e estima probabilidades de uma classe. Apesar do nome, é usada para classificação.",
    "Regressão polinomial": "Expande as variáveis em potências para representar curvas, mantendo um modelo linear nos parâmetros.",
    "Ridge": "Regressão linear com penalização L2, que reduz coeficientes e ajuda a controlar sobreajuste.",
    "Lasso": "Regressão linear com penalização L1, que pode reduzir alguns coeficientes a zero.",
    "Elastic Net": "Combina as penalizações L1 e L2 de Lasso e Ridge.",
    "Árvore de decisão": "Divide o espaço das variáveis em regiões e prevê um valor em cada região.",
    "Random Forest": "Combina árvores treinadas em amostras diferentes para produzir previsões mais estáveis.",
    "Gradient Boosting": "Constrói árvores em sequência, cada uma tentando corrigir erros das anteriores.",
    "SVR": "A regressão por vetores de suporte pode modelar padrões não lineares com um kernel.",
    "Regressão quantílica": "Estima um quantil condicional, como a mediana ou um limite superior, em vez da média.",
}

model_name = st.selectbox("Modelo para explorar", list(descriptions))
st.info(descriptions[model_name])

rng = np.random.default_rng(42)
n_samples = 500
X = rng.uniform(-3, 3, size=(n_samples, 2))
noise = rng.normal(0, 1.2, size=n_samples)
y = 3 + 1.4 * X[:, 0] - 0.8 * X[:, 1] + 1.1 * X[:, 0] ** 2 + 0.7 * np.sin(2 * X[:, 1]) + noise
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

if model_name == "Regressão logística":
    y_class = (y > np.median(y)).astype(int)
    Xc_train, Xc_test, yc_train, yc_test = train_test_split(X, y_class, test_size=0.25, random_state=42, stratify=y_class)
    classifier = make_pipeline(StandardScaler(), LogisticRegression())
    classifier.fit(Xc_train, yc_train)
    predicted_class = classifier.predict(Xc_test)
    accuracy = accuracy_score(yc_test, predicted_class)
    probabilities = classifier.predict_proba(Xc_test)[:, 1]
    st.metric("Acurácia no conjunto de teste", f"{accuracy:.1%}")
    st.caption("A classe positiva representa observações acima da mediana da variável sintética. A acurácia não mede calibração das probabilidades.")
    chart_df = pd.DataFrame({"Probabilidade da classe positiva": probabilities, "Classe real": yc_test.astype(str)})
    fig = go.Figure()
    for label, color in [("0", "#087e8b"), ("1", "#f97316")]:
        subset = chart_df[chart_df["Classe real"] == label]
        fig.add_trace(go.Histogram(x=subset["Probabilidade da classe positiva"], name=f"Classe {label}", opacity=0.65, marker_color=color))
    fig.update_layout(barmode="overlay", xaxis_title="Probabilidade estimada", yaxis_title="Contagem", height=380)
    st.plotly_chart(fig, use_container_width=True)
else:
    estimators = {
        "Regressão polinomial": make_pipeline(PolynomialFeatures(degree=2, include_bias=False), StandardScaler(), Ridge(alpha=0.5)),
        "Ridge": make_pipeline(StandardScaler(), Ridge(alpha=3.0)),
        "Lasso": make_pipeline(StandardScaler(), Lasso(alpha=0.12, max_iter=10000)),
        "Elastic Net": make_pipeline(StandardScaler(), ElasticNet(alpha=0.12, l1_ratio=0.5, max_iter=10000)),
        "Árvore de decisão": DecisionTreeRegressor(max_depth=5, random_state=42),
        "Random Forest": RandomForestRegressor(n_estimators=120, min_samples_leaf=3, random_state=42, n_jobs=-1),
        "Gradient Boosting": GradientBoostingRegressor(n_estimators=120, learning_rate=0.05, max_depth=2, random_state=42),
        "SVR": make_pipeline(StandardScaler(), SVR(C=10, epsilon=0.2, kernel="rbf")),
        "Regressão quantílica": QuantileRegressor(quantile=0.5, alpha=0.05, solver="highs"),
    }
    model = estimators[model_name]
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    r2 = r2_score(y_test, predictions)
    m1, m2, m3 = st.columns(3)
    m1.metric("MAE", f"{mae:.2f}", help="Erro absoluto médio; menor costuma ser melhor.")
    m2.metric("RMSE", f"{rmse:.2f}", help="Penaliza mais fortemente erros grandes; menor costuma ser melhor.")
    m3.metric("R²", f"{r2:.3f}", help="Proporção da variação explicada pelo modelo no teste.")

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=y_test, y=predictions, mode="markers", name="Previsões", marker=dict(color="#087e8b", size=8, opacity=0.75)))
    low = float(min(y_test.min(), predictions.min()))
    high = float(max(y_test.max(), predictions.max()))
    fig.add_trace(go.Scatter(x=[low, high], y=[low, high], mode="lines", name="Previsão perfeita", line=dict(color="#f97316", dash="dash")))
    fig.update_layout(xaxis_title="Valor real", yaxis_title="Valor previsto", height=420, legend=dict(orientation="h"))
    st.plotly_chart(fig, use_container_width=True)
    st.caption("O conjunto é sintético e intencionalmente não linear. Para comparar modelos de forma robusta, use validação cruzada e ajuste hiperparâmetros sem consultar o conjunto de teste.")
