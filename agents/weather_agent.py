"""
Weather Agent - Fetches current weather and forecast information
using the Open-Meteo API.
"""

import requests
from typing import Dict, Optional


class WeatherAgent:
    """Agent responsible for fetching weather information for a given location."""
    
    def __init__(self):
        self.base_url = "https://api.open-meteo.com/v1/forecast"
    
    def get_weather(self, latitude: float, longitude: float) -> Optional[Dict]:
        """
        Fetch current weather and forecast for given coordinates.
        
        Args:
            latitude: Latitude of the location
            longitude: Longitude of the location
            
        Returns:
            Dictionary containing weather information or None if error
        """
        try:
            params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,precipitation_probability",
                "forecast_days": 1
            }
            
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if "current" in data:
                current = data["current"]
                return {
                    "temperature": current.get("temperature_2m", "N/A"),
                    "precipitation_probability": current.get("precipitation_probability", 0),
                    "unit": data.get("current_units", {}).get("temperature_2m", "°C")
                }
            
            return None
            
        except requests.exceptions.RequestException as e:
            print(f"Weather API error: {e}")
            return None
        except Exception as e:
            print(f"Unexpected error in WeatherAgent: {e}")
            return None
    
    def format_weather_response(self, weather_data: Dict, place_name: str) -> str:
        """
        Format weather data into a human-readable response.
        
        Args:
            weather_data: Dictionary containing weather information
            place_name: Name of the place
            
        Returns:
            Formatted string response
        """
        if not weather_data:
            return f"I couldn't fetch the weather information for {place_name} at the moment."
        
        temp = weather_data.get("temperature", "N/A")
        unit = weather_data.get("unit", "°C")
        rain_chance = weather_data.get("precipitation_probability", 0)
        
        return f"In {place_name} it's currently {temp}{unit} with a chance of {rain_chance}% to rain."

