"""Download WHO's maternal mortality estimates and place names from the GHO OData API into archive/.
    python3 scripts/fetch.py        (standard library only)

Indicator MDG_0000000026 is the maternal mortality ratio estimated by the UN Maternal Mortality
Estimation Inter-agency Group (MMEIG), with uncertainty bounds, for countries, WHO regions and the
world. Country and region names come from the GHO dimension lists. Writes archive/*.json (as
downloaded) and archive/sources.json (URL, bytes, sha256, date). Requests carry an identified
User-Agent with a project contact; no personal details.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
API = "https://ghoapi.azureedge.net/api/"
FILES = {"mmr.json": API + "MDG_0000000026", "countries.json": API + "DIMENSION/COUNTRY/DimensionValues",
         "regions.json": API + "DIMENSION/REGION/DimensionValues"}

files = []
for name, url in FILES.items():
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                body = r.read()
            json.loads(body)["value"]
            break
        except Exception as e:  # noqa: BLE001 - retry network and parse errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)
    (ARCHIVE / name).write_bytes(body)
    files.append({"name": name, "url": url, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
    print(f"{url}: {len(body)} bytes")
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": files}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
