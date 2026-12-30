import json
import pandas as pd
import streamlit as st
import plotly.express as px
try:
    with open('agent_state.json') as f:
        state = json.load(f)
except FileNotFoundError:
    st.info('No readings yet')
    st.stop()
except json.JSONDecodeError:
    st.error('Unreadable history')
    st.stop()
if not state["history"]:
    st.info('No readings yet')
    st.stop()
df = pd.DataFrame(state["history"])
df["time"] = pd.to_datetime(df["time"])
latest_time = df["time"].max()
cutoff = latest_time - pd.Timedelta(hours=24)
last_24h = df[df["time"] >= cutoff].copy()
hottest = last_24h.loc[last_24h["temp_c"].idxmax()]
coldest = last_24h.loc[last_24h["temp_c"].idxmin()]
st.title('Yellowstone dashboard')
