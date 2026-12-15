# Natal chart analysis

A single-page site with a full analysis of a natal chart: every placement, house, aspect, dignity, pattern, rare signature and upcoming timing, with a drawn chart wheel.

- `index.html` is the whole site. It has no build step and no outside dependencies; open it in a browser.
- `data/chart.json` holds the computed positions.
- `scripts/compute_chart.py` recomputes them with Swiss Ephemeris (`pip install pyswisseph`, plus the ephemeris files listed in the script).

Tropical zodiac, Placidus houses with whole sign alongside, true node, mean Lilith, Egyptian terms, Chaldean faces and Dorothean triplicities.
