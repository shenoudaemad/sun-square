"""How much desert each country's electricity would need from the sun.

Inputs: annual electricity demand (OWID/Ember, 2025) and solar resource
(NASA POWER climatology at 27N 27E, Western Desert). Output: land area and
the side of the square. Standard library only.
"""
import json
import os

GHI_DAY = 6.325          # kWh/m2/day, NASA POWER climatology 2001-2020 at 27N 27E
MODULE_EFF = 0.21        # module efficiency
PR = 0.80                # performance ratio (heat, soiling, wiring, inverter)

COUNTRIES = [
    # name_ar, name_en, TWh 2025
    ("مصر", "Egypt", 244.31),
    ("المغرب", "Morocco", 48.23),
    ("نيجيريا", "Nigeria", 39.24),
    ("الإمارات", "United Arab Emirates", 177.02),
    ("السعودية", "Saudi Arabia", 454.59),
    ("جنوب أفريقيا", "South Africa", 236.84),
    ("إسبانيا", "Spain", 275.10),
    ("إيطاليا", "Italy", 311.60),
    ("المملكة المتحدة", "United Kingdom", 321.38),
    ("تركيا", "Turkey", 351.93),
    ("فرنسا", "France", 476.66),
    ("ألمانيا", "Germany", 520.27),
    ("اليابان", "Japan", 1029.86),
    ("الهند", "India", 2082.82),
    ("الولايات المتحدة", "United States", 4535.81),
    ("الصين", "China", 10563.90),
]


def yield_per_m2():
    """kWh delivered per square metre of land per year."""
    return GHI_DAY * 365 * MODULE_EFF * PR


def area_km2(twh):
    return twh * 1e9 / yield_per_m2() / 1e6


def side_km(twh):
    return area_km2(twh) ** 0.5


def build():
    rows = []
    for ar, en, twh in COUNTRIES:
        rows.append({
            "ar": ar, "en": en, "twh": twh,
            "km2": round(area_km2(twh), 1),
            "side": round(side_km(twh), 1),
        })
    return {
        "ghi_day": GHI_DAY,
        "ghi_year": round(GHI_DAY * 365, 1),
        "eff": MODULE_EFF,
        "pr": PR,
        "yield_m2": round(yield_per_m2(), 1),
        "year": 2025,
        "rows": rows,
    }


if __name__ == "__main__":
    data = build()
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "data.js"), "w", encoding="utf-8") as fh:
        fh.write("// Solar land calculator. Demand: OWID/Ember 2025. Resource: NASA POWER.\n")
        fh.write("window.SUN = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print("yield kWh/m2/yr", data["yield_m2"])
    for r in data["rows"][:6]:
        print(r["en"], r["twh"], r["km2"], r["side"])
    print("...", data["rows"][-1]["en"], data["rows"][-1]["km2"], data["rows"][-1]["side"])
