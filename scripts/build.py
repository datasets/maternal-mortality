"""Build data/*.csv from the GHO downloads in archive/.
    python3 scripts/build.py        (standard library only)

maternal-mortality.csv: one row per country and year with the MMEIG estimate and its 80% uncertainty
interval (deaths per 100,000 live births, one decimal). regions.csv: the same for WHO regions and the
world. Stops if the indicator name changes, a country has no name, or a key repeats.
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
A = ROOT / "archive"
rows = json.loads((A / "mmr.json").read_text())["value"]
names = {x["Code"]: x["Title"] for x in json.loads((A / "countries.json").read_text())["value"]}
names.update({x["Code"]: x["Title"] for x in json.loads((A / "regions.json").read_text())["value"]})
names["GLOBAL"] = "World"
if any(r["IndicatorCode"] != "MDG_0000000026" for r in rows):
    raise SystemExit("build: unexpected indicator")
f = lambda v: f"{v:.1f}" if v is not None else ""

countries, regions, seen = [], [], set()
for r in rows:
    key = (r["SpatialDim"], r["TimeDim"])
    if key in seen or r["Dim1"] is not None:
        raise SystemExit(f"build: repeated or disaggregated row {key}")
    seen.add(key)
    if r["SpatialDim"] not in names:
        raise SystemExit(f"build: no name for {r['SpatialDim']}")
    vals = [f(r["NumericValue"]), f(r["Low"]), f(r["High"])]
    if r["SpatialDimType"] == "COUNTRY":
        countries.append([r["SpatialDim"], names[r["SpatialDim"]], r["ParentLocation"] or "", r["TimeDim"], *vals])
    elif r["SpatialDimType"] in ("REGION", "GLOBAL"):
        regions.append([r["SpatialDim"].replace("GLOBAL", "WORLD"), names[r["SpatialDim"]], r["TimeDim"], *vals])
    else:
        raise SystemExit(f"build: unexpected place type {r['SpatialDimType']}")


def write(path, header, out):
    out.sort(key=lambda x: (x[0], x[header.index("year")]))
    with open(ROOT / "data" / path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(out)
    print(f"data/{path}: {len(out)} rows")


write("maternal-mortality.csv", ["country_code", "country", "who_region", "year", "mmr", "mmr_low", "mmr_high"], countries)
write("regions.csv", ["region_code", "region", "year", "mmr", "mmr_low", "mmr_high"], regions)
