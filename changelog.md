# Changelog

## v1.0.1 — 22 December 2026

- Corrected what the 630 km² means: it is the **equivalent panel surface** for a year's electricity (244.31 TWh ÷ (2,309 × 0.21 × 0.80)), not the land a project would occupy.
- The 25 × 25 km square is labelled a visual comparison, not a project footprint.
- Added a limits line: row spacing, roads and site layout are not counted, so real land is far larger.
- No change to the arithmetic.

## v1.0.0 — 22 December 2026

- First release.
- Land needed to generate a country's whole electricity from solar: 630 km² (a 25 × 25 km square) for Egypt's 244 TWh in 2025.
- Sixteen countries computed on the same assumptions, drawn as squares at the same scale.
- Inputs: NASA POWER solar climatology at 27°N 27°E (6.325 kWh/m²/day), 21% module efficiency, 0.80 performance ratio, Ember/OWID 2025 demand.
- Arabic and English, no API, no network. `python3 verify.py` recomputes every figure.
