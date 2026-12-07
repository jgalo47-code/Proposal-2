"""Builds index.html (the dashboard) from data/survey.xlsx.
Usage: pip install pandas openpyxl && python build_dashboard.py"""
import json, re
import pandas as pd

df = pd.read_excel("data/survey.xlsx")
col = lambda p: next(c for c in df.columns if p in c)
KEEP = ["Cultural, music, dance, or arts group", "Music, dance, and performing arts"]

def multi(v):
    if pd.isna(v): return []
    s = str(v)
    for i, k in enumerate(KEEP): s = s.replace(k, f"@@{i}@@")
    s = re.sub(r"\(([^)]*)\)", lambda m: "(" + m.group(1).replace(",", ";") + ")", s)
    out = []
    for p in re.split(r",\s*", s):
        p = p.strip()
        if not p: continue
        out.append(re.sub(r"@@(\d)@@", lambda m: KEEP[int(m.group(1))], p).replace(";", ","))
    return out

def prog(v):
    v = re.sub(r"\s+", " ", str(v).strip()).title()
    v = re.sub(r"^Bs ", "BS ", v)
    return v.upper() if re.fullmatch(r"Bs\w+", v) else v

rate = lambda v: int(str(v)[0]) if pd.notna(v) and str(v)[0].isdigit() else None
rows = []
for _, r in df.iterrows():
    rows.append({
        "program": prog(r[col("A1.")]), "year": str(r[col("A2.")]).strip(),
        "skills": multi(r[col("B1.")]), "interests": multi(r[col("C1.")]),
        "trainings": str(r[col("D1.")]).strip(), "topics": multi(r[col("D2.")]),
        "ratings": {k: rate(r[col(f"[{k}")]) for k in ["Technical", "Communication", "Leadership", "Creative"]},
        "activities": multi(r[col("F1.")]), "wanted": multi(r[col("G1.")]),
    })  # no names or timestamps are kept

html = open("template.html", encoding="utf-8").read().replace("__DATA__", json.dumps(rows))
open("index.html", "w", encoding="utf-8").write(html)
print(len(rows), "responses written to index.html")
