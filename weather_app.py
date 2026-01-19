import requests
import json
import os
from datetime import datetime

API_KEY = "YOUR_API_KEY"  # Replace with your OpenWeatherMap API key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
DATA_FILE = "weather_reports.json"


def fetch_weather(city):
    """
    Fetches current weather data for a given city
    from the OpenWeatherMap API.
    """
    parameters = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=parameters, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        print("Unable to fetch weather data. Please check your internet connection.")
        return None


def save_weather_report(report):
    """
    Saves weather reports locally in JSON format.
    This allows tracking weather data over time.
    """
    reports = []

    if os.path.exists(DATA_FILE) and os.path.getsize(DATA_FILE) > 0:
        with open(DATA_FILE, "r") as file:
            reports = json.load(file)

    reports.append(report)

    with open(DATA_FILE, "w") as file:
        json.dump(reports, file, indent=4)


def main():
    print("Simple Weather Report Application\n")

    city = input("Enter city: ").strip()
    date = datetime.now().strftime("%d-%m-%Y %H:%M")

    data = fetch_weather(city)

    if not data or data.get("cod") != 200:
        print("City not found or invalid request.")
        return

    # Extract required weather details
    temp = data["main"]["temp"]
    pressure = data["main"]["pressure"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"]
    wind_speed = data["wind"]["speed"]

    print("\n--- Weather Report ---")
    print(f"Date: {date}")
    print(f"City: {city}")
    print(f"Temperature: {temp}°C")
    print(f"Pressure: {pressure} hPa")
    print(f"Humidity: {humidity}%")
    print(f"Weather: {description}")
    print(f"Wind Speed: {wind_speed} m/s")

    weather_report = {
        "city": city,
        "date": date,
        "temperature": f"{temp}°C",
        "pressure": f"{pressure} hPa",
        "humidity": f"{humidity}%",
        "weather": description,
        "wind_speed": f"{wind_speed} m/s"
    }

    save_weather_report(weather_report)
    print("\nWeather report saved successfully.")


if __name__ == "__main__":
    main()
