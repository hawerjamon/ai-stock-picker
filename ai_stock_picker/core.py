import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "universe.csv"
WEIGHTS = {"value": 0.25, "quality": 0.25, "momentum": 0.20, "growth": 0.20, "sentiment": 0.10}

def load(path=None):
    p = Path(path) if path else DATA
    with p.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        for k in WEIGHTS:
            r[k] = float(r[k])
    return rows

def pick(rows):
    out = []
    for r in rows:
        s = sum(WEIGHTS[k] * r[k] for k in WEIGHTS)
        why = max(WEIGHTS, key=lambda k: r[k])
        out.append({"ticker": r["ticker"], "name": r["name"], "score": round(s, 1), "why": why})
    out.sort(key=lambda x: -x["score"])
    for i, x in enumerate(out, 1):
        x["rank"] = i
    return out
