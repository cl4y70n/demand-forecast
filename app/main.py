import streamlit as st
from preprocessing import load_data, preprocess
from model import train_model, predict
from alerts import check_stock_alert
from utils import save_predictions

st.title("Sistema de Previsão de Demanda")
df = load_data("data/historical_sales.csv")
df = preprocess(df)
st.subheader("Visualização dos Dados")
st.dataframe(df.head())

if st.button("Treinar Modelo"):
    model = train_model(df)
    st.success("Modelo treinado com sucesso!")

if st.button("Gerar Previsões"):
    model = train_model(df)
    df_pred = predict(model, df)
    st.subheader("Previsões")
    st.dataframe(df_pred.head())
    save_predictions(df_pred)
    alerts = check_stock_alert(df_pred)
    if alerts:
        st.subheader("Alertas de Estoque")
        for alert in alerts:
            st.warning(alert)
    else:
        st.success("Nenhum alerta de estoque crítico.")