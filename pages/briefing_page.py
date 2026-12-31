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
