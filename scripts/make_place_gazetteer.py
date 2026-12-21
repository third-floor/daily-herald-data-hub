"""Make a place gazetteer (place name -> coordinates) for the Archive Weather map.

The AI metadata names places as text, e.g. "Epsom, Surrey, England, United Kingdom".
This script matches every distinct place string in the hub's dated and structured records against
the GeoNames "cities1000" table (all places with 1,000+ inhabitants) that ships
with the `reverse_geocoder` package, and writes the result to
site/assets/place_gazetteer_auto.json.

How a place string is matched, most specific first:
  1. its first part (e.g. "Epsom"), within the string's country, preferring a
     candidate whose county/region also appears in the string   -> "exact"
  2. otherwise each later part in turn, e.g. "Hyde Park, London, ..." is placed
     at London                                                  -> "parent"
  Strings that only name a county, a country or a region are left unmapped,
  because a dot in the middle of England would be misleading.

Usage (after a build, or against the live site):
  pip install reverse_geocoder
  python scripts/make_place_gazetteer.py _site/data
  python scripts/make_place_gazetteer.py https://third-floor.github.io/daily-herald-data-hub/data

A gazetteer added as a `place_gazetteer` lookup source takes precedence over this
file in the page, so hand-corrected coordinates can replace these at any time.
"""
import csv, json, os, re, sys, unicodedata, urllib.request
from collections import Counter, defaultdict
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "site" / "assets" / "place_gazetteer_auto.json"

COUNTRY_CC = {
    "united kingdom": "GB", "england": "GB", "scotland": "GB", "wales": "GB", "northern ireland": "GB",
    "great britain": "GB", "uk": "GB", "ireland": "IE", "republic of ireland": "IE", "france": "FR",
    "germany": "DE", "west germany": "DE", "east germany": "DE", "italy": "IT", "spain": "ES",
    "portugal": "PT", "netherlands": "NL", "holland": "NL", "belgium": "BE", "switzerland": "CH",
    "austria": "AT", "norway": "NO", "sweden": "SE", "denmark": "DK", "finland": "FI", "iceland": "IS",
    "poland": "PL", "czechoslovakia": "CZ", "czech republic": "CZ", "hungary": "HU", "greece": "GR",
    "russia": "RU", "soviet union": "RU", "ussr": "RU", "united states": "US", "united states of america": "US",
    "usa": "US", "canada": "CA", "australia": "AU", "new zealand": "NZ", "south africa": "ZA",
    "india": "IN", "egypt": "EG", "israel": "IL", "palestine": "IL", "japan": "JP", "china": "CN",
    "malta": "MT", "cyprus": "CY", "gibraltar": "GI", "kenya": "KE", "nigeria": "NG", "ghana": "GH",
    "jamaica": "JM", "turkey": "TR", "yugoslavia": "RS", "romania": "RO", "bulgaria": "BG",
    "luxembourg": "LU", "monaco": "MC", "isle of man": "IM", "jersey": "JE", "guernsey": "GG",
    "argentina": "AR", "brazil": "BR", "mexico": "MX", "singapore": "SG", "hong kong": "HK",
}
UK_NATIONS = {"england", "scotland", "wales", "northern ireland"}


def norm(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[’']", "", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def load_rows(base):
    base = base.rstrip("/")
    def get(rel):
        if re.match(r"https?://", base):
            with urllib.request.urlopen(base + "/" + rel) as r:
                return json.loads(r.read().decode("utf-8"))
        return json.loads(Path(base, rel).read_text(encoding="utf-8"))
    manifest = get("manifest.json")
    rows = []
    # The dated records (Archive Weather) and the structured records (Place Map):
    # the second also holds the places of photographs that have no date.
    for view in ("widgets/dates", "widgets/compact_v6"):
        for f in manifest["files"].get(view, []):
            rows += get(view + "/" + f["file"])
    return rows


def place_strings(value):
    if not value:
        return []
    if isinstance(value, str):
        t = value.strip()
        if t[:1] in "[{":
            try:
                value = json.loads(t)
            except ValueError:
                pass
    if isinstance(value, str):
        return [p.strip() for p in value.split(";") if p.strip()]
    out = []
    for item in value if isinstance(value, list) else [value]:
        if isinstance(item, dict):
            item = item.get("name_standardised") or item.get("display_name") or item.get("name") or ""
        if str(item).strip():
            out.append(str(item).strip())
    return out


def main(base):
    import reverse_geocoder
    table = Path(os.path.dirname(reverse_geocoder.__file__), "rg_cities1000.csv")
    by_name = defaultdict(list)
    with open(table, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            by_name[norm(r["name"])].append(r)

    counts = Counter()
    for row in load_rows(base):
        for col in ("gem_places_depicted", "gem_places_mentioned", "places_dep", "places_men"):
            for p in place_strings(row.get(col)):
                counts[p] += 1

    # Every country name pycountry knows, plus the historical and informal names above.
    try:
        import pycountry
        for c in pycountry.countries:
            for nm in {c.name, getattr(c, "common_name", c.name), getattr(c, "official_name", c.name)}:
                COUNTRY_CC.setdefault(norm(nm), c.alpha_2)
    except ImportError:
        pass

    # Rough centre of each county/region, to check that a town matched by name is
    # in the county the place string names (e.g. Hockley, Essex is not Hockley, Birmingham).
    region_points = defaultdict(list)
    for rows_ in by_name.values():
        for c in rows_:
            for a in (c["admin2"], c["admin1"]):
                if a:
                    region_points[(c["cc"], norm(a))].append((float(c["lat"]), float(c["lon"])))

    def region_centre(cc, name):
        pts = [p for (rcc, rn), ps in region_points.items() if rcc == cc and (name == rn or f" {name} " in f" {rn} " or f" {rn} " in f" {name} ") for p in ps]
        if len(pts) < 3:
            return None
        return sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)

    def km(a, b):
        from math import radians, sin, cos, asin, sqrt
        la1, lo1, la2, lo2 = map(radians, (a[0], a[1], b[0], b[1]))
        h = sin((la2 - la1) / 2) ** 2 + cos(la1) * cos(la2) * sin((lo2 - lo1) / 2) ** 2
        return 6371 * 2 * asin(sqrt(h))

    out, stats = [], Counter()
    for raw, n in counts.most_common():
        parts = [p.strip() for p in raw.split(",") if p.strip()]
        nparts = [norm(p) for p in parts]
        cc = next((COUNTRY_CC[p] for p in reversed(nparts) if p in COUNTRY_CC), None)
        if cc is None and any(p in UK_NATIONS for p in nparts):
            cc = "GB"
        best, level = None, None
        for i, part in enumerate(nparts):
            # country and nation names are never matched as places
            if part in COUNTRY_CC or part in UK_NATIONS:
                break
            # GeoNames calls some places "City of Westminster", "Royal Leamington Spa", …;
            # "Greater London" is placed at London.
            names = [part, "city of " + part, "royal " + part, "london" if part == "greater london" else ""]
            cands = [c for n in names if n for c in by_name.get(n, []) if cc and c["cc"] == cc]
            if not cands:
                continue
            context = nparts[i + 1:]
            def fits(c):
                pt = (float(c["lat"]), float(c["lon"]))
                for region in context:
                    if region in COUNTRY_CC or region in UK_NATIONS:
                        break
                    centre = region_centre(cc, region)
                    if centre is not None:
                        return km(pt, centre) <= 70
                return len(cands) == 1     # no county to check against: only if the name is unique
            good = [c for c in cands if fits(c)]
            if not good:
                continue
            best, level = good[0], ("exact" if i == 0 else "parent")
            break
        if not best:
            stats["unmapped"] += 1
            continue
        stats[level] += 1
        out.append({
            "raw_place": raw,
            "display_place": parts[0],
            "normalized_place": parts[0] if level == "exact" else f"{parts[0]} ({best['name']})",
            "map_place": best["name"],
            "region": best["admin2"] or best["admin1"],
            "country": best["cc"],
            "latitude": round(float(best["lat"]), 5),
            "longitude": round(float(best["lon"]), 5),
            "place_type": "place" if level == "exact" else "within " + best["name"],
            "confidence": "high" if level == "exact" else "approximate",
            "records": n,
        })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")).replace("},{", "},\n{"), encoding="utf-8")
    mapped = sum(r["records"] for r in out)
    total = sum(counts.values())
    print(f"{len(counts):,} distinct place strings; {stats['exact']:,} matched exactly, {stats['parent']:,} placed at a parent place, "
          f"{stats['unmapped']:,} unmapped. Mapped place mentions: {mapped:,} of {total:,} ({mapped / max(total, 1):.0%}).")
    print("Wrote", OUT)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "_site/data")
