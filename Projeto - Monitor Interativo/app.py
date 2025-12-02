import pandas as pd
import streamlit as st
import plotly.express as px

# titulos
st.title("II Simpósio Científico do DCET - UNIFAP")
st.subheader("Visualização de dados de queimadas - Fonte: INPE")

#Definição de uma sidebar
Dados = st.sidebar.selectbox('Selecione a data', ['2025-11-25', '2025-11-26', '2025-11-27', '2025-11-28', '2025-11-29', '2025-11-30'])

csv_file = f'dados/focos_diario_br_{Dados.replace("-", "")}.csv'

df = pd.read_csv(csv_file)
amapa = df[df['estado'] == 'AMAPÁ']

#figura 1

fig = px.scatter_mapbox(
    amapa, lat='lat', 
    lon='lon',
    size='frp',
    color='municipio',
    hover_name='municipio',
    hover_data=['frp', 'data_hora_gmt'],
    mapbox_style='open-street-map',
    zoom=5, center={'lat': 1.5, 'lon': -52.0},
    title=f'Focos de Calor no Amapá {Dados}'
    )
st.plotly_chart(fig)
fig.show()