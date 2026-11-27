import requests
import plotly.graph_objects as go
from datetime import date, timedelta
import streamlit as st

def find_city(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    geo = requests.get(url, params={"name": city, "count": 1}).json()
    if "results" not in geo:
        return None
    return geo["results"][0]

def get_current(place):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "current": "temperature_2m,wind_speed_10m",
    }
    return requests.get(url, params=params).json()["current"]

def get_forecast(place):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "daily": "temperature_2m_max,temperature_2m_min",
        "forecast_days": 7,
        "timezone": "auto",
    }
    return requests.get(url, params=params).json()["daily"]

def get_history(place, days=30):
    end = date.today() - timedelta(days=5)
    start = end - timedelta(days=days)

    url = "https://archive-api.open-meteo.com/v1/archive"
    params = {
        "latitude": place["latitude"],
        "longitude": place["longitude"],
        "start_date": start.isoformat(),
        "end_date": end.isoformat(),
        "daily": "temperature_2m_max,temperature_2m_min",
        "timezone": "auto",
    }
    return requests.get(url, params=params).json()["daily"]


def make_chart(title, daily, markers=True):
    mode = "lines+markers" if markers else "lines"
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=daily["time"], y=daily["temperature_2m_max"],
        name="High", mode=mode, line=dict(color="#ef553b"),
    ))
    fig.add_trace(go.Scatter(
        x=daily["time"], y=daily["temperature_2m_min"],
        name="Low", mode=mode, line=dict(color="#636efa"),
        fill="tonexty", fillcolor="rgba(99, 110, 250, 0.15)",
    ))

    fig.update_layout(
        title=title,
        yaxis_title="Temperature (°C)",
        hovermode="x unified",
    )
    return fig

def plot_forecast(place, daily):
    return make_chart(f"7-day forecast: {place['name']}, {place['country']}", daily)


def plot_history(place, daily):
    return make_chart(f"Past 30 days: {place['name']}, {place['country']}", daily, markers=False)


st.title("WeatherScope")
city = st.text_input("Search a city", "Lagos")

if city:
    place = find_city(city)
    if place is None:
        st.error("Couldn't find that city, try again.")
    else:
        current = get_current(place)
        st.subheader(f"{place['name']}, {place['country']}")

        col1, col2 = st.columns(2)
        col1.metric("Temperature", f"{current['temperature_2m']}°C")
        col2.metric("Wind", f"{current['wind_speed_10m']} km/h")

        tab1, tab2 = st.tabs(["7-day forecast", "Past 30 days"])
        with tab1:
            st.plotly_chart(plot_forecast(place, get_forecast(place)))
        with tab2:
            st.plotly_chart(plot_history(place, get_history(place)))