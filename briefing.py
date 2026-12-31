import json
import os
import time
from datetime import datetime
from zoneinfo import ZoneInfo
import requests

LAT, LON = 44.5979, -110.5612
PLACE = "Yellowstone"
PLANS = "Day hike tomorrow, starting at 9 a.m., returning by 12 p.m."

url = (
    "https://api.open-meteo.com/v1/forecast"
    f"?latitude={LAT}&longitude={LON}"
    "&daily=temperature_2m_max,temperature_2m_min,"
    "precipitation_probability_max,wind_speed_10m_max"
    "&timezone=auto&forecast_days=2"
)

r = requests.get(url, timeout=30)
r.raise_for_status()
data = r.json()
tomorrow = {name: values[1] for name, values in data["daily"].items()}

prompt = (f"Write a short briefing for going on a hike in Yellowstone. Include advice for when to hike, what to wear, and what weather to expect. Do not invent information like trail closures or ratings; tell me to check trail conditions locally. Keep the briefing under 120 words. Place: {PLACE}. Plans: {PLANS}. Weather information: {json.dumps(tomorrow)}")

key = os.environ.get("OPENAI_API_KEY")

if not key:
    print("No OPENAI_API_KEY set: demo mode, no AI model called.")
    text = (
        f"**Demo mode (no AI model called).** Tomorrow in {PLACE}: "
        f"high {tomorrow['temperature_2m_max']} °C, "
        f"low {tomorrow['temperature_2m_min']} °C, "
        f"{tomorrow['precipitation_probability_max']}% chance of rain or snow, "
        f"wind up to {tomorrow['wind_speed_10m_max']} km/h."
    )
    source = "demo"
else:
    raise SystemExit("A real AI call is reserved for the teacher’s demo.")

campsite_tz = ZoneInfo(data["timezone"])
with open("briefing.json", "w") as f:
    json.dump({
        "made_at": datetime.now(campsite_tz).strftime("%a %b %d, %I:%M %p"),
        "date": tomorrow["time"],
        "forecast": tomorrow,
        "briefing": text,
        "source": source,
        "timezone": data["timezone"],
    }, f, indent=2)

print(text)
