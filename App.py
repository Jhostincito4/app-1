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
import matplotlib.pyplot as plt

st.subheader("Gráfica estilo Colab – Matplotlib")

# Crear figura
fig, ax = plt.subplots(figsize=(8, 4))

# Gráfico identico al de Colab
df.groupby("weather")['temp_max'].mean().plot(kind='bar', ax=ax)

ax.set_title("Temperatura máxima por clima (estilo Colab)")
ax.set_xlabel("Clima")
ax.set_ylabel("Temperatura máxima")

# Mostrar en Streamlit
st.pyplot(fig)

