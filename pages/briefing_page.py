import json
import streamlit as st

st.set_page_config(page_title="Camp briefing", page_icon="🥾", layout="wide")
st.title("Tomorrow's camp briefing")

try:
    with open("briefing.json") as f:
        b = json.load(f)
except FileNotFoundError:
    st.info("No briefing yet. Run the Daily Briefing workflow.")
    st.stop()
except json.JSONDecodeError:
    st.error("The briefing file is unreadable right now.")
    st.stop()
    
from datetime import datetime
from zoneinfo import ZoneInfo

fc = b["forecast"]

def to_f(c):
    return round(c * 9 / 5 + 32, 1)

def to_mph(kmh):
    return round(kmh * 0.621, 1)

st.caption(f"For {b['date']} · written {b['made_at']}")

today = datetime.now(ZoneInfo(b["timezone"])).date().isoformat()
if b["date"] < today:
    st.warning("This briefing is out of date. Check the Daily Briefing workflow.")

col1, col2, col3, col4 = st.columns(4)
with col1:
    with st.container(border=True):
        st.metric(":red[High]", f"{to_f(fc['temperature_2m_max'])} °F")
with col2:
    with st.container(border=True):
        st.metric(":blue[Low]", f"{to_f(fc['temperature_2m_min'])} °F")
with col3:
    with st.container(border=True):
        st.metric("Rain or snow", f"{fc['precipitation_probability_max']} %")
with col4:
    with st.container(border=True):
        st.metric("Strongest wind", f"{to_mph(fc['wind_speed_10m_max'])} mph")

with st.container(border=True):
    st.markdown(b["briefing"])

if b["source"] == "ai":
    st.caption("Written by an AI model. Check its advice against the numbers above and local trail conditions.")
else:
    st.caption("Demo mode: written by plain code from the numbers above. No AI model was used.")
