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
st.metric(f"High, {hottest['time']:%a %I %p}", f"{hottest['temp_c']} °C")
st.metric(f"Low, {coldest['time']:%a %I %p}", f"{coldest['temp_c']} °C")
st.caption(f"Last reading: {latest_time}. Number of readings: {len(last_24h)}")
fig = px.line(last_24h, x="time", y="temp_c", labels={"time": "Time", "temp_c": "Temperature (°C)"})
st.plotly_chart(fig)
def packing_advice(low_c, high_c):
    advice = []
    if low_c < 10:
        advice.append("Pack warm!")
    if high_c > 30:
        advice.append("Pack light!")
    if not advice:
        advice.append("Pack light for a mild day.")
    return advice
st.subheader("Packing advice")
for tip in packing_advice(coldest["temp_c"], hottest["temp_c"]):
    st.write(tip)