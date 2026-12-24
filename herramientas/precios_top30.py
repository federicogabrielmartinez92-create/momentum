"""Prueba aparte: cierres diarios de las acciones que pasaron por el top 30 de calidad en diciembre."""
import pandas as pd
import yfinance as yf
t = ['BKNG','DECK','ANET','NVDA','ABNB','MELI','NOW','TSM','MA','YELP','ASML','ADBE','VRSN','ANF','META','SNDK','MU','TS','HMY','V',
     'NFLX','PBR','LRCX','RACE','CAH','AXP','GOOGL','ITUB','PYPL','MSFT','INFY','SPY']
raw = yf.download(t, start="2026-11-25", auto_adjust=True, group_by="ticker", progress=False, threads=False)
px = pd.DataFrame({x: raw[x]["Close"] for x in t if x in raw.columns.get_level_values(0)}).dropna(how="all")
px.index = px.index.strftime("%Y-%m-%d")
px.round(4).to_json("resultado_precios_top30.json", orient="split")
print(px.tail(3))
