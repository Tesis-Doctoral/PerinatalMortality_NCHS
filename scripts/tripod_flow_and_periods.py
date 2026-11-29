# -*- coding: utf-8 -*-
"""TRIPOD+AI items 16 and 20a-20c of the perinatal model (M5): flow of the products of pregnancy from the NCHS files to the
analysed population, the complete records and the model sample, by period (development 2016-2021, temporal test
2022-2023), and the distribution of the outcome, its components and the predictors of version 2b in each period.

Reads only what the notebooks already produced: the counts of data/outputs_02_count_audit.txt (notebook 02), the sample
sizes of data/outputs_05_main_evaluation.txt (notebook 05) and the contract tables data/contract/perinatal_nchs_v1/
(notebook 03) and data/contract/perinatal_nchs_v2b/ (notebook 09). Writes aggregates only:
data/outputs_tripod_flow_periods.txt (+ _es) and figures/tripod_flow.png (+ _es). Run from the root of the repository:
python scripts/tripod_flow_and_periods.py
"""
import re
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
V1 = ROOT / "data" / "contract" / "perinatal_nchs_v1"
V2B = ROOT / "data" / "contract" / "perinatal_nchs_v2b"
OUT = ROOT / "data" / "outputs_tripod_flow_periods.txt"
FIG = ROOT / "figures"
PERIODS = {"development 2016-2021": list(range(2016, 2022)), "temporal test 2022-2023": [2022, 2023]}

# ----------------------------------------------------------------------------- flow (item 20a)
txt02 = (ROOT / "data" / "outputs_02_count_audit.txt").read_text(encoding="utf-8").splitlines()
c1 = []
year = None
for line in txt02[txt02.index(next(l for l in txt02 if l.startswith("== Q-C1"))) + 3:]:
    if not line.strip():
        break
    parts = line.split()
    if parts[0].isdigit():
        year = int(parts[0]); parts = parts[1:]
    c1.append([year, parts[0]] + [int(v) for v in parts[1:]])
c1 = pd.DataFrame(c1, columns=["year", "component", "records", "foreign_resident", "ga_unknown", "ga_under_22",
                               "ga_over_47", "population"])
assert (c1[["foreign_resident", "ga_unknown", "ga_under_22", "ga_over_47", "population"]].sum(axis=1) == c1["records"]).all(), \
    "the flow of Q-C1 does not add up"
i2 = txt02.index(next(l for l in txt02 if l.startswith("== Q-C2")))
hdr = txt02[i2 + 1].split()
c2 = {}
for line in txt02[i2 + 3:]:
    if not line.strip():
        break
    v = line.split(); c2[int(v[0])] = dict(zip(hdr, [float(x) for x in v[1:]]))
c2 = pd.DataFrame(c2).T
txt05 = (ROOT / "data" / "outputs_05_main_evaluation.txt").read_text(encoding="utf-8")
samp = {k: [int(x) for x in re.search(rf"^{re.escape(k)}\s+(\d+)\s+(\d+)\s+(\d+)\s*$", txt05, re.M).groups()]
        for k in PERIODS}

flow = {}
for name, ys in PERIODS.items():
    lb = c1[(c1.component == "live_birth") & c1.year.isin(ys)].sum(numeric_only=True)
    fd = c1[(c1.component == "fetal_death") & c1.year.isin(ys)].sum(numeric_only=True)
    q2 = c2.loc[ys].sum()
    pop = int(lb["population"] + fd["population"])
    assert pop == int(q2["products"]) == samp[name][0], "outputs_02 and outputs_05 differ"
    assert int(q2["events"]) == samp[name][1]
    comp = ev_comp = 0
    for y in ys:
        t = pq.read_table(V1 / f"year_{y}.parquet", columns=["n_unknown", "label_main"])
        k = t.column("n_unknown").to_numpy() == 0
        comp += int(k.sum()); ev_comp += int(t.column("label_main").to_numpy().astype(bool)[k].sum())
    flow[name] = {
        "records in the NCHS files: live births": int(lb["records"]),
        "records in the NCHS files: fetal deaths": int(fd["records"]),
        "excluded: mother not a US resident": int(lb["foreign_resident"] + fd["foreign_resident"]),
        "excluded: gestational age unknown": int(lb["ga_unknown"] + fd["ga_unknown"]),
        "excluded: gestational age under 22 weeks": int(lb["ga_under_22"] + fd["ga_under_22"]),
        "excluded: gestational age over 47 weeks": int(lb["ga_over_47"] + fd["ga_over_47"]),
        "analysed population (22-47 weeks): products": pop,
        "analysed population: live births": int(lb["population"]),
        "analysed population: fetal deaths": int(fd["population"]),
        "perinatal deaths (events)": int(q2["events"]),
        "events: fetal deaths": int(q2["fetal"]),
        "events: early neonatal deaths (0-6 days)": int(q2["early_neonatal"]),
        "perinatal deaths per 1,000": f"{1000 * q2['events'] / q2['products']:.2f}",
        "complete records (24 parameters of version 1)": comp,
        "events in complete records": ev_comp,
        "model sample: all events + 2% of the other products": samp[name][2]}
flow = pd.DataFrame(flow)

# ----------------------------------------------------------------------------- distributions (items 16, 20b, 20c)
CONT = ["age", "bmi", "mother_height", "cigarettes_first_trimester", "lmp_month_sin", "lmp_month_cos"]
VARS = ["age", "race_black", "race_hispanic", "race_asian", "race_other", "educ_some_college", "educ_bachelor_plus",
        "born_outside_us", "wic", "prior_living_1", "prior_living_2plus", "prior_child_died", "interval_lt18",
        "interval_18_59", "interval_60plus", "prior_cesarean", "bmi", "smoked_before_pregnancy",
        "care_after_first_trimester", "no_prenatal_care", "pregestational_diabetes", "chronic_hypertension",
        "infertility_treatment", "multiple_pregnancy", "gestational_diabetes", "gestational_hypertension", "eclampsia",
        "smoked_during_pregnancy", "mother_height", "cigarettes_first_trimester", "fertility_drugs",
        "assisted_reproduction", "male_product", "lmp_month_sin", "lmp_month_cos"]
OUTC = ["label_main", "label_fetal", "label_early_neonatal", "label_ge28"]
acc = {p: {} for p in PERIODS}
for p, ys in PERIODS.items():
    for y in ys:
        t = pq.read_table(V2B / f"year_{y}.parquet", columns=OUTC + VARS + ["n_unknown"])
        cols = {v: t.column(v).to_numpy(zero_copy_only=False).astype("float64") for v in OUTC + VARS}
        cols["any_unknown"] = (t.column("n_unknown").to_numpy() > 0).astype("float64")
        for v, x in cols.items():
            ok = ~np.isnan(x)
            a = acc[p].setdefault(v, np.zeros(4))
            a += [len(x), ok.sum(), x[ok].sum(), (x[ok] ** 2).sum()]
        del t, cols
assert len(VARS) == 35
rows = {}
for v in OUTC + ["any_unknown"] + VARS:
    r = {}; st = {}
    for p in PERIODS:
        n, k, s1, s2 = acc[p][v]
        m = s1 / k; sd = np.sqrt(max(s2 / k - m * m, 0)); st[p] = (m, sd)
        r["measure"] = "per 1,000" if v in OUTC else "mean (SD)" if v in CONT else "%"
        r[p] = (f"{1000 * m:.2f}" if v in OUTC else f"{m:.2f} ({sd:.2f})" if v.startswith("lmp") else
                f"{m:.1f} ({sd:.1f})" if v in CONT else f"{100 * m:.1f}")
        r[f"{p}: % unknown"] = round(100 * (n - k) / n, 1)
    (m0, s0), (m1, s1_) = st.values()
    pooled = np.sqrt((s0 ** 2 + s1_ ** 2) / 2)
    r["standardized difference"] = round((m1 - m0) / pooled, 3) if pooled > 0 else 0.0
    rows[v] = r
dist = pd.DataFrame(rows).T
dist.index.name = "variable"
big = dist.index[dist["standardized difference"].abs() >= 0.10].tolist()

# ----------------------------------------------------------------------------- Spanish labels
ES = {"records in the NCHS files: live births": "registros en los archivos del NCHS: nacidos vivos",
      "records in the NCHS files: fetal deaths": "registros en los archivos del NCHS: muertes fetales",
      "excluded: mother not a US resident": "excluidos: madre no residente en EE. UU.",
      "excluded: gestational age unknown": "excluidos: edad gestacional desconocida",
      "excluded: gestational age under 22 weeks": "excluidos: edad gestacional menor de 22 semanas",
      "excluded: gestational age over 47 weeks": "excluidos: edad gestacional mayor de 47 semanas",
      "analysed population (22-47 weeks): products": "población analizada (22-47 semanas): productos",
      "analysed population: live births": "población analizada: nacidos vivos",
      "analysed population: fetal deaths": "población analizada: muertes fetales",
      "perinatal deaths (events)": "muertes perinatales (eventos)", "events: fetal deaths": "eventos: muertes fetales",
      "events: early neonatal deaths (0-6 days)": "eventos: muertes neonatales precoces (0 a 6 días)",
      "perinatal deaths per 1,000": "muertes perinatales por 1.000",
      "complete records (24 parameters of version 1)": "registros completos (24 parámetros de la versión 1)",
      "events in complete records": "eventos en los registros completos",
      "model sample: all events + 2% of the other products": "muestra del modelo: todos los eventos + 2% de los demás productos",
      "development 2016-2021": "desarrollo 2016-2021", "temporal test 2022-2023": "prueba temporal 2022-2023",
      "label_main": "muerte perinatal", "label_fetal": "muerte fetal", "label_early_neonatal": "muerte neonatal precoz",
      "label_ge28": "muerte perinatal de 28 semanas o más", "any_unknown": "algún predictor desconocido (versión 1)",
      "standardized difference": "diferencia estandarizada", "variable": "variable", "per 1,000": "por 1.000",
      "% unknown": "% desconocido", "mean (SD)": "media (DE)", "measure": "medida"}
def es(s):
    s = str(s)
    for k in sorted(ES, key=len, reverse=True):
        s = s.replace(k, ES[k])
    return s
def to_es(df):
    d = df.copy(); d.index = [es(i) for i in d.index]; d.columns = [es(c) for c in d.columns]
    return d.map(lambda v: es(v) if isinstance(v, str) else v)

note_en = ("Standardized difference = (temporal - development) / pooled SD, on the known values; |d| >= 0.10 is the usual "
           "threshold of a relevant difference. Variables with |d| >= 0.10: " + (", ".join(big) or "none") + ". "
           "lmp_month_sin and lmp_month_cos code the month of the last menstrual period on a circle.")
note_es = ("Diferencia estandarizada = (temporal - desarrollo) / DE combinada, con los valores conocidos; |d| >= 0,10 es el "
           "umbral usual de una diferencia relevante. Variables con |d| >= 0,10: " + (", ".join(big) or "ninguna") + ". "
           "lmp_month_sin y lmp_month_cos codifican el mes de la última menstruación sobre un círculo.")
with pd.option_context("display.width", 250, "display.max_columns", 20, "display.max_colwidth", 80):
    OUT.write_text("TRIPOD+AI items 16 and 20a-20c: flow of the products of pregnancy and development vs temporal-test "
                   "distributions (aggregates only)\n\n== Flow of the products of pregnancy by period (item 20a)\n" +
                   flow.to_string() + "\n\n== Outcome and predictors of version 2b by period (items 16, 20b and 20c; "
                   "whole population, no sampling)\n" + dist.to_string() + "\n" + note_en + "\n", encoding="utf-8")
    OUT.with_name(OUT.stem + "_es.txt").write_text(
        "Ítems 16 y 20a a 20c de TRIPOD+AI: flujo de los productos del embarazo y distribuciones de desarrollo frente a "
        "la prueba temporal (solo agregados)\n\n== Flujo de los productos del embarazo por período (ítem 20a)\n" +
        to_es(flow).to_string() + "\n\n== Desenlace y predictores de la versión 2b por período (ítems 16, 20b y 20c; toda "
        "la población, sin muestreo)\n" + to_es(dist).to_string() + "\n" + note_es + "\n", encoding="utf-8")

# ----------------------------------------------------------------------------- figure (flow diagram)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

def fmt(n, lang):
    s = f"{int(n):,}"
    return s.replace(",", ".") if lang == "es" else s

def draw(lang):
    import textwrap
    L = {"en": {"rec": "Records in the NCHS files", "lb": "live births", "fd": "fetal deaths", "excl": "Excluded",
                "nonres": "mother not a US resident", "gaunk": "gestational age unknown", "lt22": "under 22 weeks",
                "gt47": "over 47 weeks", "pop": "Analysed population (22–47 weeks)", "products": "products",
                "ev": "perinatal deaths", "per": "per 1,000", "of": "of them", "and": "and", "early": "early neonatal deaths",
                "comp": "complete records, 24 parameters (sensitivity D3)", "events": "events", "sample": "Model sample",
                "rows": "rows: all events + 2% of the other products, weighted to the population",
                "use": ["Development: search, 3 × 5 cross-validation and final fit of each version (notebooks 04 to 10)",
                        "Temporal test: a single evaluation of each version fitted on 2016–2021 (notebooks 05 to 09)"],
                "title": "Flow of the products of pregnancy by period — perinatal model NCHS (M5)"},
         "es": {"rec": "Registros en los archivos del NCHS", "lb": "nacidos vivos", "fd": "muertes fetales", "excl": "Excluidos",
                "nonres": "madre no residente en EE. UU.", "gaunk": "edad gestacional desconocida", "lt22": "menos de 22 semanas",
                "gt47": "más de 47 semanas", "pop": "Población analizada (22–47 semanas)", "products": "productos",
                "ev": "muertes perinatales", "per": "por 1.000", "of": "de ellas", "and": "y", "early": "muertes neonatales precoces",
                "comp": "registros completos, 24 parámetros (sensibilidad D3)", "events": "eventos", "sample": "Muestra del modelo",
                "rows": "filas: todos los eventos + 2% de los demás productos, ponderadas a la población",
                "use": ["Desarrollo: búsqueda, validación cruzada 3 × 5 y ajuste final de cada versión (notebooks 04 a 10)",
                        "Prueba temporal: una sola evaluación de cada versión ajustada con 2016–2021 (notebooks 05 a 09)"],
                "title": "Flujo de los productos del embarazo por período — modelo perinatal NCHS (M5)"}}[lang]
    W = lambda t, n=44: "\n".join(textwrap.wrap(t, n))
    fig, ax = plt.subplots(figsize=(13, 9.6)); ax.set_xlim(0, 13); ax.set_ylim(0.7, 10.4); ax.axis("off")
    def box(x, y, w, h, text, fc, ha="center"):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                    fc=fc, ec="#4A5A6A", lw=1.1))
        ax.text(x if ha == "center" else x - w / 2 + 0.2, y, text, ha=ha, va="center", fontsize=9.5, linespacing=1.35)
    arr = dict(arrowstyle="-|>", color="#4A5A6A", lw=1.1)
    for k, (p, col) in enumerate(zip(PERIODS, ["#DCE8F5", "#F5E6D3"])):
        f = flow[p]; x = 3.25 + 6.5 * k; xl = x - 1.9
        ax.text(x, 10.05, (["Desarrollo 2016–2021", "Prueba temporal 2022–2023"] if lang == "es" else
                           ["Development 2016–2021", "Temporal test 2022–2023"])[k], ha="center", fontsize=12.5, weight="bold")
        box(x, 9.1, 5.4, 0.9, f"{L['rec']}\n{fmt(f.iloc[0], lang)} {L['lb']} · {fmt(f.iloc[1], lang)} {L['fd']}", col)
        ax.annotate("", xy=(xl, 5.95), xytext=(xl, 8.65), arrowprops=arr)
        box(x + 0.85, 7.25, 3.9, 1.75, f"{L['excl']}\n• {L['nonres']}: {fmt(f.iloc[2], lang)}\n• {L['gaunk']}: {fmt(f.iloc[3], lang)}"
                                      f"\n• {L['lt22']}: {fmt(f.iloc[4], lang)}\n• {L['gt47']}: {fmt(f.iloc[5], lang)}",
            "#F2F2F2", ha="left")
        ax.annotate("", xy=(x - 1.1, 7.25), xytext=(xl, 7.25), arrowprops=arr)
        rate = f.iloc[12].replace(".", ",") if lang == "es" else f.iloc[12]
        box(x, 4.8, 5.4, 2.2, f"{L['pop']}\n{fmt(f.iloc[6], lang)} {L['products']}\n{L['ev']}: {fmt(f.iloc[9], lang)} "
                              f"({rate} {L['per']})\n{L['of']}: {fmt(f.iloc[10], lang)} {L['fd']}\n{L['and']} {fmt(f.iloc[11], lang)} {L['early']}"
                              f"\n{L['comp']}:\n{fmt(f.iloc[13], lang)} ({fmt(f.iloc[14], lang)} {L['events']})", col)
        ax.annotate("", xy=(x, 3.0), xytext=(x, 3.68), arrowprops=arr)
        box(x, 2.4, 5.4, 1.1, f"{L['sample']}\n{fmt(f.iloc[15], lang)} {W(L['rows'], 50)}", col)
        ax.text(x, 1.6, W(L["use"][k], 62), ha="center", va="top", fontsize=9, color="#333333")
    ax.set_title(L["title"], fontsize=13.5, pad=4)
    FIG.mkdir(exist_ok=True)
    fig.savefig(FIG / ("tripod_flow_es.png" if lang == "es" else "tripod_flow.png"), dpi=200, bbox_inches="tight")
    plt.close(fig)

draw("en"); draw("es")
print(flow.to_string()); print(); print(dist.to_string()); print(note_en)
