# Observatório Climático Local - Cuiabá/MT

## Objetivo
Organizar e analisar dados meteorológicos históricos de Cuiabá/MT para produzir informações iniciais sobre temperatura e precipitação, úteis à compreensão das condições climáticas locais.

## Público-alvo
Moradores do Centro, estudantes, trabalhadores e pessoas interessadas nas condições meteorológicas de Cuiabá. Foco em trabalhadores informais que se deslocam a pé e de ônibus no Centro.

## Recorte
- Localidade: Cuiabá/MT
- Coordenadas: latitude -15.6014, longitude -56.0979
- Período: 01/10/2026 a 30/10/2026 (30 dias)
- Variáveis: temperatura máxima diária (°C), temperatura mínima diária (°C) e precipitação diária (mm)
- Fonte: Open-Meteo Historical Weather API
- Fuso: America/Cuiaba
- Coleta realizada em: 18/11/2026

## Estrutura
- coleta.py: consulta a API e preserva a resposta integral em JSON.
- banco.py: tratamento, validação e carga no DuckDB.
- grafico.py: gera gráfico de temperatura máxima e mínima de 30 dias.
- dados/: JSON original e banco gerado durante a execução.
- docs/escopo-1/AE2/: relatório técnico.

## Preparação
Recomendado Python 3.10 ou superior.
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt

## Como executar
python coleta.py
python banco.py
py -m streamlit run app.py

## Dicionário de dados - Tabela principal: clima_diario
PK: (cidade, data) - CREATE OR REPLACE, sem duplicar se rodar de novo.

cidade VARCHAR - Fixo Cuiaba - Não nulo
data DATE - time Open-Meteo - Não nulo
latitude DOUBLE - -15.6014 - Não nulo
longitude DOUBLE - -56.0979 - Não nulo
temperatura_maxima_c DOUBLE - temperature_2m_max - Permite NULL, nunca vira zero
temperatura_minima_c DOUBLE - temperature_2m_min - Permite NULL
precipitacao_mm DOUBLE - precipitation_sum - Permite NULL, >=0

Regra: ausência não é zero. Valores ausentes são preservados como NULL e excluídos do cálculo.

## Consultas
Dia chuvoso = precipitacao_mm >= 1.0mm
- Média das máximas: AVG(temperatura_maxima_c) = 33.87°C
- Pico: MAX(temperatura_maxima_c) = 39.5°C em 24/10/2026
- Total chuva: SUM(precipitacao_mm) = 83.8mm em 7 dias chuvosos

## Qualidade
Contagem 30 dias, duplicidade 0, nulos permitidos, tipos DATE/DOUBLE, faixa -10 a 50°C e precip >=0, cobertura completa. Se falhar: re-coletar, deduplicar, manter NULL.

## Limitações e ética
Dados são de reanálise por grade (ERA5 via Open-Meteo), não de estação física local. Não devem ser descritos como medições diretas de estação local sem confirmação. Análise de 30 dias não representa clima de longo prazo, não é previsão. Não inclui sensação térmica e umidade do solo.

Aviso: Estimativa de modelo, comparar com fonte oficial UFMT/INMET. A estação UFMT registrou 99mm só na madrugada de 14 para 15/10 com alagamentos, e o total CEMADEN ficou perto da normal de 128.6mm. Pelo modelo outubro pareceria seco, mas metade da chuva caiu numa só noite.

## Resultados
- Média das máximas: 33.87°C
- Pico: 39.5°C em 24/10/2026
- Total chuva modelo: 83.8mm
