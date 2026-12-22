"""Checks for sun-square. Run: python3 verify.py  (exit 0 = all pass)."""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import model  # noqa: E402

checks = []


def check(name, ok, detail=""):
    checks.append((name, bool(ok), detail))


def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return f.read()


required = ["index.html", "app.js", "data.js", "model.py", "verify.py",
            "README.md", "LICENSE", "changelog.md"]
missing = [f for f in required if not os.path.exists(os.path.join(HERE, f))]
check("all 8 files present", not missing, str(missing))

html = read("index.html")
app = read("app.js")
readme = read("README.md")
raw = read("data.js")
data = json.loads(raw[raw.index("{"): raw.rindex("}") + 1])
rows = data["rows"]

# ---- arithmetic ----
y = data["ghi_day"] * 365 * data["eff"] * data["pr"]
check("yield per m2 is 387-389 kWh", 387 <= y <= 389, "%.1f" % y)
check("yield matches data.js", abs(y - data["yield_m2"]) < 0.2)
eg = rows[0]
check("Egypt is first and is 244.31 TWh", eg["en"] == "Egypt" and abs(eg["twh"] - 244.31) < 0.01)
check("Egypt area is 625-635 km2", 625 <= eg["km2"] <= 635, "%.1f" % eg["km2"])
check("Egypt square side is 24.5-25.5 km", 24.5 <= eg["side"] <= 25.5, "%.1f" % eg["side"])
check("area equals twh / yield", all(abs(r["km2"] - r["twh"] * 1e9 / y / 1e6) < 0.2 for r in rows))
check("side equals sqrt(area)", all(abs(r["side"] - r["km2"] ** 0.5) < 0.1 for r in rows))
check("16 countries", len(rows) == 16, "%d" % len(rows))
check("China is the largest", max(rows, key=lambda r: r["km2"])["en"] == "China")
check("Nigeria is the smallest", min(rows, key=lambda r: r["km2"])["en"] == "Nigeria")
check("every demand is positive", all(r["twh"] > 0 for r in rows))
check("demands are 2025 figures", data["year"] == 2025)
check("share of Egypt's area is 0.06-0.07%", 0.06 <= eg["km2"] / 1001450 * 100 <= 0.07,
      "%.4f" % (eg["km2"] / 1001450 * 100))

# ---- page ----
check("page loads data.js and app.js", 'src="data.js"' in html and 'src="app.js"' in html)
ar_blocks = len(re.findall(r'class="[^"]*\bar\b', html))
en_blocks = len(re.findall(r'class="[^"]*\ben\b', html))
check("page is bilingual (>=12 blocks each)", ar_blocks >= 12 and en_blocks >= 12, "%d/%d" % (ar_blocks, en_blocks))
check("page has viewport meta and a title", 'name="viewport"' in html and "<title>" in html)
check("no external script, style or font", not re.search(r'<(script|link)[^>]+(src|href)="https?://', html))
check("app.js makes no network calls", "fetch(" not in app and "XMLHttpRequest" not in app)
ids = set(re.findall(r'getElementById\("([^"]+)"\)', app))
missing_ids = sorted(i for i in ids if 'id="%s"' % i not in html)
check("every id app.js needs exists in the page", not missing_ids, str(missing_ids))
check("page cites NASA POWER and OWID", "power.larc.nasa.gov" in html and "ourworldindata.org" in html)
check("page states the assumptions", "٢١٪" in html and "0.80" in html)
check("page says this is annual energy, not power",
      "طاقة سنوية مش قدرة" in html and "annual energy, not power" in html)
check("page calls it equivalent panel area, not land",
      "مساحة ألواح مكافئة" in html and "Equivalent panel area" in html)
check("page says the square is not a project footprint",
      "مش بصمة أرض مشروع" in html and "not a project footprint" in html)
check("page lists row spacing and layout as not counted",
      "تباعد الصفوف" in html and "Row spacing, roads and site layout are not counted" in html)
check("README carries the same panel-area framing",
      "سطح الألواح" in readme and "panel surface" in readme)

# ---- README ----
check("README has both languages", "# مربع الشمس" in readme and "# The sun square" in readme)
check("README states the limits", "حدود لازم تتعرف" in readme and "## Limits" in readme)
check("README carries the live link", "https://shenoudaemad.github.io/sun-square/" in readme)
check("README says how to run it", "python3 -m http.server" in readme)
check("changelog has v1.0.0", "v1.0.0" in read("changelog.md"))
check("license is MIT", "MIT License" in read("LICENSE"))

failed = [c for c in checks if not c[1]]
for name, ok, detail in checks:
    print(("PASS  " if ok else "FAIL  ") + name + (("  [" + detail + "]") if detail and not ok else ""))
print("\n%d checks, %d passed, %d failed" % (len(checks), len(checks) - len(failed), len(failed)))
sys.exit(1 if failed else 0)
