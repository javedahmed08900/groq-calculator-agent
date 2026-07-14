import os
from typing import Union

import requests
from dotenv import load_dotenv


# Load API keys from the .env file
load_dotenv()


Number = Union[int, float]


def calculate(
    operation: str,
    number1: Number,
    number2: Number,
) -> Number:
    """
    Perform a basic arithmetic calculation.

    Supported operations:
    add, subtract, multiply, divide
    """

    if operation == "add":
        return number1 + number2

    if operation == "subtract":
        return number1 - number2

    if operation == "multiply":
        return number1 * number2

    if operation == "divide":
        if number2 == 0:
            raise ValueError("Division by zero is not allowed.")

        return number1 / number2

    raise ValueError(
        "Unsupported operation. "
        "Use add, subtract, multiply, or divide."
    )


def get_weather(city: str) -> str:
    """
    Get the current weather for a city using WeatherAPI.
    """

    weather_api_key = os.getenv("WEATHER_API_KEY")

    if not weather_api_key:
        raise ValueError(
            "WEATHER_API_KEY is missing from the .env file."
        )

    url = "https://api.weatherapi.com/v1/current.json"

    params = {
        "key": weather_api_key,
        "q": city,
        "aqi": "no",
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10,
        )

        response.raise_for_status()

    except requests.RequestException as error:
        raise ValueError(
            f"Weather API request failed: {error}"
        ) from error

    data = response.json()

    location = data["location"]["name"]
    country = data["location"]["country"]
    temperature = data["current"]["temp_c"]
    feels_like = data["current"]["feelslike_c"]
    condition = data["current"]["condition"]["text"]
    humidity = data["current"]["humidity"]
    wind_speed = data["current"]["wind_kph"]

    return (
        f"Current weather in {location}, {country}: "
        f"{temperature}°C, feels like {feels_like}°C, "
        f"{condition}, humidity {humidity}%, "
        f"wind speed {wind_speed} km/h."
    )