#!/usr/bin/env python3
"""
Cierre mensual — genera los bloques de KPIs (Orgánico + Paid) de una nota de periodo
a partir de exports CSV de las pestañas del Sheet 'Modelo de Datos Social'.
Determinista, sin LLM. Aplica las reglas de agregación del Diccionario de Datos.

Uso:
  python3 cierre_mensual.py --mes 2026-06 --organic organic.csv --paid paid.csv
"""
import argparse, sys
import pandas as pd

def month_mask(df, col, mes):
    s = df[col].astype(str).str.strip()
    # admite '2026-06', '2026-06-01', o fechas parseables
    dt = pd.to_datetime(s, errors="coerce", dayfirst=False)
    by_dt = dt.dt.strftime("%Y-%m") == mes
    by_str = s.str.startswith(mes)
    return by_dt.fillna(False) | by_str

def num(df, col):
    return pd.to_numeric(df[col], errors="coerce").fillna(0) if col in df.columns else 0

def orgánico(path, mes, warns):
    df = pd.read_csv(path)
    df = df[month_mask(df, "fecha", mes)]
    if df.empty:
        warns.append(f"Orgánico: sin filas para {mes}.")
        return "_(sin datos de orgánico para el mes)_"
    # aditivas: preferimos columnas _dia (incremento diario, se suman sin doble conteo)
    dia_cols = ["impresiones_dia","reproducciones_dia","likes_reacciones_dia",
                "comentarios_dia","compartidos_dia","guardados_dia"]
    if "impresiones_dia" not in df.columns:
        warns.append("Orgánico: faltan columnas *_dia; uso *_acum con MAX por post (ver diccionario).")
        impres = df.groupby("post_id").agg({"impresiones_acum":"max"})["impresiones_acum"].sum()
        inter = 0
        for c in ["likes_reacciones_acum","comentarios_acum","compartidos_acum","guardados_acum"]:
            if c in df.columns:
                inter += df.groupby("post_id")[c].max().sum()
    else:
        impres = num(df,"impresiones_dia").sum()
        inter = sum(num(df,c).sum() for c in
                    ["likes_reacciones_dia","comentarios_dia","compartidos_dia","guardados_dia"])
    posts = df["post_id"].nunique() if "post_id" in df.columns else len(df)
    er = (inter/impres*100) if impres else 0
    out = ["| KPI | Valor |","|---|---|",
           f"| Posts | {posts:,} |",
           f"| [[Impresiones]] totales | {int(impres):,} |",
           f"| [[Interacciones]] totales | {int(inter):,} |",
           f"| [[Engagement Rate]] | {er:.2f}% |"]
    if "Followers" not in df.columns and "followers" not in df.columns:
        warns.append("Orgánico: no hay columna de followers en el Sheet → los KPIs de seguidores no se autocompletan.")
    return "\n".join(out)

def paid(path, mes, warns):
    df = pd.read_csv(path)
    df = df[month_mask(df, "fecha", mes)]
    if df.empty:
        warns.append(f"Paid: sin filas para {mes}.")
        return "_(sin datos de paid para el mes)_"
    group_col = "producto" if "producto" in df.columns else "campaña"
    if group_col != "producto":
        warns.append("Paid: no hay columna 'producto' → agrupo por 'campaña'. "
                     "Para KPIs por producto (Tarjetas, Sueldos, ...), agregá una columna 'producto' al Sheet.")
    rows = ["| "+group_col.capitalize()+" | Gasto | Impresiones | Clics enlace | CPM | CPC | CTR |",
            "|---|---|---|---|---|---|---|"]
    for g, sub in df.groupby(group_col):
        spend = num(sub,"importe_gastado").sum()
        impr = num(sub,"impresiones").sum()
        cl_link = num(sub,"clics_enlace").sum()
        cl_tot = num(sub,"clics_totales").sum()
        cpm = spend/impr*1000 if impr else 0
        cpc = spend/cl_tot if cl_tot else 0
        ctr = cl_link/impr*100 if impr else 0
        rows.append(f"| {g} | ${spend:,.0f} | {int(impr):,} | {int(cl_link):,} | "
                    f"${cpm:,.2f} | ${cpc:,.2f} | {ctr:.2f}% |")
    return "\n".join(rows)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mes", required=True)
    ap.add_argument("--organic")
    ap.add_argument("--paid")
    a = ap.parse_args()
    warns = []
    print(f"# KPIs {a.mes} (autogenerado — pegar en la nota de periodo)\n")
    if a.organic:
        print("## Orgánico — KPIs\n"+orgánico(a.organic, a.mes, warns)+"\n")
    if a.paid:
        print("## Paid — KPIs\n"+paid(a.paid, a.mes, warns)+"\n")
    if warns:
        print("---\n**Avisos:**")
        for x in warns: print("-", x)

if __name__ == "__main__":
    main()
