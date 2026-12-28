import json
import requests
import os
try:
    with open("agent_state.json", "r") as file:
        state = json.load(file)
except FileNotFoundError:
    state = {"history": []}
LATITUDE = 44.5979
LONGITUDE = -110.5612

response = requests.get(
    "https://api.open-meteo.com/v1/forecast",
    params={
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "current": "temperature_2m",
        "timezone": "America/Los_Angeles",
    },
)
print("API status:", response.status_code)
response.raise_for_status()
data = response.json()

def send_discord(message):
    url = os.environ.get("DISCORD_WEBHOOK_URL")
    if not url:
        print("No webhook set. Would have sent:", message)
        return
    result = requests.post(
        url,
        json={"content": message},
        timeout=30,
    )
    print("Discord status:", result.status_code)

reading = {
    "time": data["current"]["time"],
    "temp_c": data["current"]["temperature_2m"]
}
history = state["history"]

if history and history[-1]["time"] == reading["time"]:
    print("Duplicate reading; skipping:", reading["time"])
else:
    alerts = []
    temp = reading["temp_c"]

    if history:
        previous = history[-1]["temp_c"]
        record_low = min(item["temp_c"] for item in history)
        record_high = max(item["temp_c"] for item in history)

        if temp < record_low:
            alerts.append(f"New record low: {temp} °C")
        if temp > record_high:
            alerts.append(f"New record high: {temp} °C")
        if previous > 0 and temp <= 0:
            alerts.append(f"Freeze alert: dropped to {temp} °C")
        if previous < 32 and temp >= 32:
            alerts.append(f"Heat alert: reached {temp} °C")

    for message in alerts:
        send_discord(message)

    history.append(reading)
    with open("agent_state.json", "w") as file:
        json.dump(state, file, indent=2)
    print("Saved reading:", reading)

send_discord(f"Test: agent ran, temperature {reading['temp_c']} °C")
