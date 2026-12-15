"""Recompute the natal chart data used by the site.

Requires: pip install pyswisseph
Ephemeris files (sepl_18.se1, semo_18.se1, seas_18.se1, sefstars.txt) from
https://github.com/aloistr/swisseph/tree/master/ephe, placed in EPHE_PATH.
Usage: python scripts/compute_chart.py /path/to/ephe > data/chart.json
"""
import json, sys
import swisseph as swe

EPHE_PATH = sys.argv[1] if len(sys.argv) > 1 else "./ephe"
swe.set_ephe_path(EPHE_PATH)

# 27 Dec 2000, 1:24 PM EST (UT-5, no daylight saving in December) = 18:24 UT
LAT, LON = 39.4015, -76.6019  # Towson, Maryland
JD = swe.julday(2000, 12, 27, 18 + 24 / 60)

BODIES = {
    "Sun": swe.SUN, "Moon": swe.MOON, "Mercury": swe.MERCURY, "Venus": swe.VENUS,
    "Mars": swe.MARS, "Jupiter": swe.JUPITER, "Saturn": swe.SATURN, "Uranus": swe.URANUS,
    "Neptune": swe.NEPTUNE, "Pluto": swe.PLUTO, "North Node": swe.TRUE_NODE,
    "Chiron": swe.CHIRON, "Lilith": swe.MEAN_APOG, "Ceres": swe.CERES,
    "Pallas": swe.PALLAS, "Juno": swe.JUNO, "Vesta": swe.VESTA,
}

def main():
    out = {"jd_ut": JD, "lat": LAT, "lon": LON, "bodies": {}}
    for name, body in BODIES.items():
        ecl = swe.calc_ut(JD, body, swe.FLG_SWIEPH | swe.FLG_SPEED)[0]
        equ = swe.calc_ut(JD, body, swe.FLG_SWIEPH | swe.FLG_EQUATORIAL)[0]
        out["bodies"][name] = {"lon": round(ecl[0], 4), "speed": round(ecl[3], 4),
                               "decl": round(equ[1], 3)}
    cusps, ascmc = swe.houses(JD, LAT, LON, b"P")
    out["placidus_cusps"] = [round(c, 4) for c in cusps]
    out["asc"], out["mc"], out["vertex"] = round(ascmc[0], 4), round(ascmc[1], 4), round(ascmc[3], 4)
    sun, moon, asc = out["bodies"]["Sun"]["lon"], out["bodies"]["Moon"]["lon"], ascmc[0]
    out["lots"] = {"Fortune": round((asc + moon - sun) % 360, 4),   # day chart formula
                   "Spirit": round((asc + sun - moon) % 360, 4)}
    json.dump(out, sys.stdout, indent=2)

if __name__ == "__main__":
    main()
