import streamlit as st
import pandas as pd
import os
def ai_explain(planet_name, distance_ly, tech, size, threat):
    if threat > 2:
        verdict = "HIGH PRIORITY - Observe First"
        reason = f"{planet_name} is only {distance_ly:.1f} light-years away. With tech level {tech} and size {size}, even after dividing by distance squared, the score stays high."
        action = "Recommendation: Put this at top of telescope queue."
    elif threat > 0.1:
        verdict = "MEDIUM PRIORITY"
        reason = f"{planet_name} is {distance_ly:.1f} light-years away. Distance is cutting the score, but tech + size keep it relevant."
        action = "Recommendation: Keep on watchlist."
    else:
        verdict = "LOW PRIORITY - Skip For Now"
        reason = f"{planet_name} is {distance_ly:.1f} light-years away. Inverse-square law (1/distance^2) drops the score to near zero."
        action = "Recommendation: Don't spend telescope time yet."
    return f"### 🤖 AI Briefing: {verdict}\n\n{reason}\n\n**{action}**"
BASE=os.path.dirname(os.path.abspath(__file__))
try:

    df = pd.read_csv(os.path.join(BASE, "NASAplanets_small.csv"), comment="#")
    df = df.drop_duplicates(subset=['pl_name'])

        # Only fill if column actually exists
    if 'st_age' in df.columns:
        df['st_age'] = df['st_age'].fillna(5.0)
    if 'sy_dist' in df.columns:
        df['sy_dist'] = df['sy_dist'].fillna(100.0)
    if 'pl_rade' in df.columns:
        df['pl_rade'] = df['pl_rade'].fillna(1.0)

    st.success(f"Loaded {len(df)} planets!")
    st.write("Columns in your file:", df.columns.tolist())



except Exception as e:
    st.error(f"REAL ERROR:{e}")
    df=None
st.title("Dark Forest Threat Analysis")
# Cosmic background
st.markdown("""
<style>
/* Force ALL input text to be black on white */
input, textarea, [data-baseweb="select"] * {
    color: black !important;
    background-color: white !important;
}
/* Dropdown menu options */
div[data-baseweb="menu"] * {
    color: black !important;
    background-color: white !important;
}
/* Labels above boxes */
label {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)
st.write("Testing")
st.markdown("threats are marked here on the scale on the basis of distance,technological  level,and size of planet")
if df is not None:
 planet_list = df["pl_name"].dropna().unique().tolist()
 st.write(f"DEBUG: {len(planet_list)} planets loaded")
 st.write(planet_list[:3])
search = st.text_input("🔍 Search planet name", "Proxima")

def clean(s):
        return "".join(ch for ch in s.lower() if ch.isalnum())

filtered = [p for p in planet_list if clean(search) in clean(p)]

if not filtered:
        st.warning("No planet found. Try just 'Proxima' or 'Kepler'")
else:
    planet_name = st.selectbox("Select a planet", filtered[:20])
    row = df[df["pl_name"] == planet_name].iloc[0]
    distance_pc = float(row["sy_dist"])
    distance_ly = distance_pc * 3.26156
    size = float(row["pl_rade"])
    st.write(f"Real distance from NASA file: {distance_ly:.1f} light years")
    st.write(f"Real size from NASA file: {size} Earth radii")
    tech = st.slider("Kardashev scale (how smart and techy are the aliens?)", 1, 7, 1)
    suspicion = st.slider("Suspicion (how hostile?)", 1, 10, 5)
    threat = (size * tech * suspicion * 10) / (distance_ly ** 2 + 1)
    st.write("the threat level is :", threat)
    st.markdown(ai_explain(planet_name, distance_ly, tech, size, threat))
