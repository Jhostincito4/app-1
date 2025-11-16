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

import matplotlib.pyplot as plt
import seaborn as sns

st.subheader("Temperaturas Medias por Mes (Gráfica estilo Colab)")

# --- Gráfica 1: Temperaturas Medias por Mes ---
monthly_temps = df.groupby('month')[['temp_max', 'temp_min']].mean().reset_index()

fig1, ax1 = plt.subplots(figsize=(12, 6))
ax1.plot(monthly_temps['month'], monthly_temps['temp_max'], marker='o', label='Temp. Máxima')
ax1.plot(monthly_temps['month'], monthly_temps['temp_min'], marker='o', label='Temp. Mínima')

ax1.set_title('Temperatura Media Máxima y Mínima por Mes en Seattle')
ax1.set_xlabel('Mes')
ax1.set_ylabel('Temperatura (°C)')
ax1.legend()
ax1.grid(True)

plt.xticks(rotation=45)
st.pyplot(fig1)

# ----------------------------------------------------

st.subheader("Distribución de Precipitación (Gráfica estilo Colab)")

rainy_days = df[df['precipitation'] > 0]

fig2, ax2 = plt.subplots(figsize=(10, 6))
sns.histplot(rainy_days['precipitation'], kde=True, bins=30, ax=ax2)

ax2.set_title('Distribución de la Precipitación (Solo días con lluvia)')
ax2.set_xlabel('Precipitación (mm)')
ax2.set_ylabel('Frecuencia')

st.pyplot(fig2)

