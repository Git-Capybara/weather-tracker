# weather-tracker
A weather tracker for Yellowstone.
 This project helps with planning for a camping trip in Yellowstone by showing daily weather with a helpful AI feature that gives advice for the day.
A rule-based agent runs on a timer in a borrowed computer and writes down the data it fetches from open-meteo in a "notebook". It then decides whether to send an alert or not. A dashboard updates based on the agent's readings, and an AI model gives advice for the day based on forecast information.
The daily briefing uses AI, but the decisions on packing advice and whether to send an alert remain rules. My version runs in demo mode.
A limitation might be AI hallucinations or false advice; a possible improvement would be fetching information like trail data to help with hiking plans.
