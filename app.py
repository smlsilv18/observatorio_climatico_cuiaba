import streamlit as st
import pandas as pd
import duckdb
from pathlib import Path

st.set_page_config(page_title="Observatório Climático - Cuiabá", layout="wide")
st.title("Observatório Climático - Cuiabá / MT")
st.write("Fonte: Open-Meteo Archive API | Latitude: -15.6014, Longitude: -56.0979 | Período: 01/10/2026 a 30/10/2026 | Fuso: America/Cuiaba")

# Lê do banco criado por banco.py - não da API direto, para não contradizer README e documento
DB = Path(__file__).parent / "dados" / "observatorio.duckdb"
con = duckdb.connect(str(DB))
df = con.execute("SELECT * FROM clima_diario ORDER BY data").df()
con.close()

df["data"] = pd.to_datetime(df["data"])

# PLANO DE ANÁLISE - com fórmulas
# media_max = AVG(temperatura_maxima_c) | maior_temp = MAX(temperatura_maxima_c)
# total_chuva = SUM(precipitacao_mm) | dia_chuvoso = precipitacao_mm >= 1.0 mm
# Ausências = NULL, ignoradas nas médias, não zeradas.

media_max = df["temperatura_maxima_c"].mean()
maior = df.loc[df["temperatura_maxima_c"].idxmax()]
total_chuva = df["precipitacao_mm"].sum()
dias_chuvosos = (df["precipitacao_mm"] >= 1.0).sum()
nulos = df.isna().sum()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Média das Máximas", f"{media_max:.2f} °C")
col2.metric("Maior Temperatura", f"{maior['temperatura_maxima_c']:.1f} °C em {maior['data'].strftime('%d/%m')}")
col3.metric("Chuva total 30 dias (modelo)", f"{total_chuva:.1f} mm")
col4.metric("Dias chuvosos (>=1mm)", f"{dias_chuvosos} dias")

st.warning("⚠️ Dados de modelo (GFS 0.25°) - passível de viés. Total modelo 83,8mm vs Oficial UFMT/INMET 99mm vs Normal CEMADEN 128,6mm. Em caso de divergência >10mm: 1) Priorizar o dado oficial, 2) Revisar a coleta no banco.py, 3) Registrar na aba Validação.")

st.subheader("Gráfico de 30 dias")
st.line_chart(df.set_index("data")[["temperatura_maxima_c", "temperatura_minima_c"]])

st.subheader("Tabela - clima_diario")
st.dataframe(df)
st.caption(f"Valores ausentes mantidos como NULL: {nulos.to_dict()} | Chave primária: data (DATE) | Tipos: DOUBLE para variáveis meteorológicas. Limitacão: estimativa de modelo, não caracteriza tendência de longo prazo.")

st.subheader("Comunicação extensionista")
st.write("Público: moradores de Cuiabá, escolas e defesa civil. Ética: informar que é modelo, citar fonte oficial, não gerar alarme. Devolutiva: este painel e resumo mensal devolvido à comunidade com linguagem simples.")
