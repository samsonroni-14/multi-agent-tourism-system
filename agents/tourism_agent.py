"""
Tourism AI Agent - Parent agent that orchestrates the multi-agent system.
Coordinates Weather Agent and Places Agent to provide comprehensive tourism information.
"""

from typing import Dict, Optional
from agents.weather_agent import WeatherAgent
from agents.places_agent import PlacesAgent


class TourismAgent:
    """
    Parent agent that orchestrates child agents (Weather and Places)
    to provide comprehensive tourism information.
    """
    
    def __init__(self):
        self.weather_agent = WeatherAgent()
        self.places_agent = PlacesAgent()
    
    def process_query(self, user_input: str, place_name: str) -> Dict:
        """
        Process user query and determine what information to fetch.
        
        Args:
            user_input: The user's input text
            place_name: The place the user wants to visit
            
        Returns:
            Dictionary containing weather_info, places_info, and formatted response
        """
        # Normalize input for analysis
        input_lower = user_input.lower()
        
        # Determine what information is needed
        needs_weather = any(keyword in input_lower for keyword in [
            "temperature", "weather", "rain", "forecast", "climate"
        ])
        needs_places = any(keyword in input_lower for keyword in [
            "places", "visit", "attractions", "tourist", "see", "go", "plan", "trip"
        ])
        
        # If neither is explicitly mentioned, assume both are needed
        if not needs_weather and not needs_places:
            needs_weather = True
            needs_places = True
        
        # Initialize response components
        weather_info = None
        places_info = None
        coordinates = None
        place_exists = False
        
        # First, verify the place exists by trying to geocode it
        coords_data = self.places_agent.get_coordinates(place_name)
        
        if not coords_data:
            # Place doesn't exist
            return {
                "place_exists": False,
                "response": f"I don't know if this place exists. Could you please check the spelling or provide more details about the location?"
            }
        
        place_exists = True
        coordinates = coords_data
        
        # Fetch weather information if needed
        if needs_weather:
            weather_info = self.weather_agent.get_weather(
                coordinates["lat"],
                coordinates["lon"]
            )
        
        # Fetch places information if needed
        if needs_places:
            places_data = self.places_agent.get_places_for_location(place_name)
            if places_data:
                places_info = places_data["places"]
        
        # Format the response
        response = self._format_response(
            place_name,
            weather_info,
            places_info,
            needs_weather,
            needs_places
        )
        
        return {
            "place_exists": True,
            "weather_info": weather_info,
            "places_info": places_info,
            "coordinates": coordinates,
            "response": response
        }
    
    def _format_response(
        self,
        place_name: str,
        weather_info: Optional[Dict],
        places_info: Optional[list],
        needs_weather: bool,
        needs_places: bool
    ) -> str:
        """
        Format the final response combining weather and places information.
        
        Args:
            place_name: Name of the place
            weather_info: Weather data dictionary
            places_info: List of tourist places
            needs_weather: Whether weather info was requested
            needs_places: Whether places info was requested
            
        Returns:
            Formatted response string
        """
        response_parts = []
        
        # Add weather information
        if needs_weather and weather_info:
            weather_response = self.weather_agent.format_weather_response(
                weather_info,
                place_name
            )
            response_parts.append(weather_response)
        
        # Add places information
        if needs_places and places_info:
            places_response = f"In {place_name} these are the places you can go:\n"
            for place in places_info:
                places_response += f"• {place}\n"
            response_parts.append(places_response.strip())
        
        # Combine responses
        if len(response_parts) == 2:
            # Both weather and places
            return f"{response_parts[0]}. And {response_parts[1].lower()}"
        elif len(response_parts) == 1:
            return response_parts[0]
        else:
            return f"I couldn't fetch information for {place_name} at the moment. Please try again later."

