# Weather Report Application (Python)

This is a simple Python command-line application that fetches and displays real-time weather information for a user-specified city.

The application consumes the OpenWeatherMap API, processes the response, and saves weather reports locally in JSON format. It was built to practice working with external APIs, JSON data handling, and basic error handling in Python.


## Features
- Fetches real-time weather data using the OpenWeatherMap API
- Displays temperature, humidity, pressure, wind speed, and weather description
- Handles invalid city names and network errors gracefully
- Saves weather reports locally in a JSON file
- Simple and easy-to-use command-line interface


## Technologies Used
- Python
- Requests library
- OpenWeatherMap API
- JSON and file handling
- Datetime module


## How It Works
1. The user enters a city name.
2. The application sends a request to the OpenWeatherMap API.
3. The API response is parsed and relevant weather data is extracted.
4. Weather information is displayed in the terminal.
5. The report is saved locally in a JSON file.

