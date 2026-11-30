"""Prueba aparte: estado de la cartera de calidad con el precio de ahora."""
import json
from pathlib import Path
import pandas as pd
import yfinance as yf
RAIZ = Path(__file__).resolve().parents[1]
E = json.loads((RAIZ / "cartera_calidad.json").read_text(encoding="utf-8"))
tick = sorted(set(E["posiciones"]) | {"SPY"})
px = yf.download(tick, start="2026-10-01", auto_adjust=True, progress=False, threads=False)["Close"].ffill()
base = px[px.index <= pd.Timestamp(E["ultima_fecha"])].iloc[-1]
ult = px.iloc[-1]
out = {"fecha_precio": str(px.index[-1].date()), "caja": E["caja"] * ult["SPY"] / base["SPY"], "acciones": {}}
for t, p in E["posiciones"].items():
    v = p["valor"] * ult[t] / base[t]
    e = px[px.index <= pd.Timestamp(p["fecha_entrada"])].iloc[-1]
    out["acciones"][t] = {"valor": v, "costo": p["costo"], "desde": p["fecha_entrada"], "res": (v / p["costo"] - 1) * 100,
                          "spy_desde": float(ult["SPY"] / e["SPY"] - 1) * 100,
                          "semana": float(ult[t] / px[t].iloc[-6] - 1) * 100, "max_dd": float(ult[t] / px[t].max() - 1) * 100}
out["total"] = out["caja"] + sum(a["valor"] for a in out["acciones"].values())
i0 = px[px.index <= pd.Timestamp("2026-10-14")].iloc[-1]
out["spy_desde_inicio"] = float(ult["SPY"] / i0["SPY"] - 1) * 100
out["spy_semana"] = float(ult["SPY"] / px["SPY"].iloc[-6] - 1) * 100
Path("resultado_variacion_hoy.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
