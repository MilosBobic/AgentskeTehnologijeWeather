import streamlit as st

from weather_service import get_weather
from ai_service import analyze_weather

st.set_page_config(
    page_title="AI Weather Assistant",
    page_icon="🌤️"
)

st.title("🌤️ AI Weather Assistant")

city = st.text_input(
    "Enter city name"
)

if st.button("Get Forecast"):

    if not city:
        st.warning(
            "Please enter a city."
        )

    else:

        weather = get_weather(city)

        if weather is None:

            st.error(
                "City not found."
            )

        else:

            st.subheader(
                "Current Weather"
            )

            st.write(
                f"📍 City: {weather['city']}"
            )

            st.write(
                f"🌡️ Temperature: {weather['temperature']} °C"
            )

            st.write(
                f"💧 Humidity: {weather['humidity']}%"
            )

            st.write(
                f"💨 Wind: {weather['wind_speed']} m/s"
            )

            st.write(
                f"☁️ Description: {weather['description']}"
            )

            with st.spinner(
                "AI is analyzing..."
            ):

                analysis = analyze_weather(
                    weather
                )

            st.subheader(
                "AI Recommendation"
            )

            st.write(analysis)
