# WeatherScope 🌦️

A weather dashboard built with Python and Streamlit. Search any city and see current conditions, a 7-day forecast, and the past 30 days of temperatures, all in interactive charts.

![Main view](screenshots/MAIN.png)

## Features
- Search any city worldwide
- Current temperature and wind speed
- 7-day forecast with a high/low temperature band
- 30-day weather history
- Interactive charts (hover, zoom, toggle lines)

## Tech
Python, Streamlit, Plotly, Requests, and the free [Open-Meteo API](https://open-meteo.com/) (no API key needed).

## Run it locally
```
pip install -r requirements.txt
streamlit run weather.py
```

## What I learned
## What I learned
- **APIs and JSON:** how to request live data from a web API with `requests` and pull values out of the JSON response (Python dictionaries and lists).
- **Reusable functions:** splitting the code into small functions like `find_city`, `get_forecast` and `get_history` made it much easier to add new features without rewriting things.
- **Data visualisation:** I started with Matplotlib, then switched to Plotly to make the charts interactive.
- **Building a UI:** I turned a terminal script into a web app with Streamlit, using a search box, metrics and tabs.
