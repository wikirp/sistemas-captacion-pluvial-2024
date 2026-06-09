import pandas as pd

import folium

import plotly.express as px



df = pd.read_csv('scall_2024.csv', encoding='latin1')


# Implementacion que exporta un mapa en formato html

# map_center = [df['latitud'].mean(), df['longitud'].mean()]

# m = folium.Map(location=map_center, zoom_start=4, tiles='OpenStreetMap')

# for index, row in df.iterrows():
#     folium.Marker(
#         location=[row['latitud'], row['longitud']],
#         popup=row['fecha_instalacion'],  # Text that appears when clicking the marker
#         tooltip=row['instalado']  # Text that appears on hover
#     ).add_to(m)

# m.save("index.html")


# Implementacion que muestra el mapa en el navegador

fig = px.scatter_map(df, lat="latitud", lon="longitud", hover_name="fecha_instalacion", zoom=3)
fig.show()
