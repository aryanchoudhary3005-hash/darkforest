# 🌌 Dark Forest — Exoplanet Prioritization

NASA has found 5,800+ exoplanets. Telescopes like JWST can only look at a few.
Dark Forest helps decide which ones to look at first.

## How it works
1. Pick a planet from real NASA Exoplanet Archive data
2. Adjust Tech Level, Size, Suspicion sliders
3. App calculates Threat Score:
   `Threat = (Size × Tech × Suspicion × 10) / (Distance² + 1)`
4. AI Briefing explains the result in plain English

## Example
- Proxima Centauri b (4.2 ly) → HIGH PRIORITY
- Kepler-452b (1799 ly) → LOW PRIORITY (Inverse-Square Law)

## Run it
pip install -r requirements.txt
streamlit run app.py

## Built with
Python, Streamlit, Pandas, Real NASA Data
