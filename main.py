import pandas as pd
import plotly.express as px 

tabela = pd.read_csv("vendas_paises.csv")

grafico = px.bar(tabela,x="Vendas",y="País", orientation="h", color="País", 
                 text="Vendas", range_x=[0, tabela["Vendas"].max()],
                 animation_frame="Ano",animation_group="País")

grafico.show()

#grafico.write_html("corrida_vendas.html") # Abrir em html

