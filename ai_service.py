import os
import cohere
from dotenv import load_dotenv

load_dotenv()

co = cohere.ClientV2(
    api_key=os.getenv("COHERE_API_KEY")
)

def analyze_weather(weather):

    prompt = f"""
You are a weather assistant.

Weather data:
- City: {weather['city']}
- Temperature: {weather['temperature']}°C
- Humidity: {weather['humidity']}%
- Wind Speed: {weather['wind_speed']} m/s
- Description: {weather['description']}

Provide:
1. Weather summary
2. Clothing recommendation
3. Outdoor activity recommendation
4. Warnings if needed
"""

    response = co.chat(
        model="command-a-03-2025",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    print(response)

    return response.message.content[0].text
