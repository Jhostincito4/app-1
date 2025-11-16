import streamlit as st
import pandas as pd
from vega_datasets import data

df = data.seattle_weather()

st.title("Análisis ANOVA – Seattle Weather")

st.subheader("Primeras filas del dataset")
st.dataframe(df.head())

st.subheader("Distribución de clima")
st.write(df['weather'].value_counts())

st.subheader("Gráfico de temperatura máxima por condición")
st.bar_chart(df.groupby("weather")['temp_max'].mean())

st.write("Aquí iría el ANOVA que hiciste en Colab.")
