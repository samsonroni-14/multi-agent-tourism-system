"""
Places Agent - Fetches tourist attractions and places of interest
using Nominatim (for geocoding) and Overpass API (for places data).
"""

import requests
import time
from typing import List, Optional, Dict


class PlacesAgent:
    """Agent responsible for fetching tourist attractions for a given location."""
    
    def __init__(self):
        self.nominatim_url = "https://nominatim.openstreetmap.org/search"
        self.overpass_url = "https://overpass-api.de/api/interpreter"
        # Rate limiting for Nominatim (1 request per second)
        self.last_request_time = 0
    
    def get_coordinates(self, place_name: str) -> Optional[Dict]:
        """
        Get coordinates (latitude, longitude) for a place using Nominatim API.
        
        Args:
            place_name: Name of the place to geocode
            
        Returns:
            Dictionary with 'lat' and 'lon' keys, or None if not found
        """
        try:
            # Rate limiting: wait at least 1 second between requests
            current_time = time.time()
            time_since_last = current_time - self.last_request_time
            if time_since_last < 1.0:
                time.sleep(1.0 - time_since_last)
            
            params = {
                "q": place_name,
                "format": "json",
                "limit": 1
            }
            
            headers = {
                "User-Agent": "Tourism-AI-System/1.0"
            }
            
            response = requests.get(
                self.nominatim_url, 
                params=params, 
                headers=headers,
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            
            self.last_request_time = time.time()
            
            if data and len(data) > 0:
                result = data[0]
                return {
                    "lat": float(result.get("lat", 0)),
                    "lon": float(result.get("lon", 0)),
                    "display_name": result.get("display_name", place_name)
                }
            
            return None
            
        except requests.exceptions.RequestException as e:
            print(f"Geocoding API error: {e}")
            return None
        except Exception as e:
            print(f"Unexpected error in PlacesAgent geocoding: {e}")
            return None
    
    def get_tourist_places(self, latitude: float, longitude: float, limit: int = 5) -> List[str]:
        """
        Fetch tourist attractions near given coordinates using Overpass API.
        
        Args:
            latitude: Latitude of the location
            longitude: Longitude of the location
            limit: Maximum number of places to return (default: 5)
            
        Returns:
            List of place names
        """
        try:
            # Overpass QL query to find tourist attractions, monuments, and places of interest
            query = f"""
            [out:json][timeout:25];
            (
              node["tourism"~"attraction|museum|gallery|zoo|theme_park"]["name"](around:5000,{latitude},{longitude});
              node["historic"~"monument|castle|palace|ruins"]["name"](around:5000,{latitude},{longitude});
              node["leisure"~"park|nature_reserve"]["name"](around:5000,{latitude},{longitude});
              way["tourism"~"attraction|museum|gallery|zoo|theme_park"]["name"](around:5000,{latitude},{longitude});
              way["historic"~"monument|castle|palace|ruins"]["name"](around:5000,{latitude},{longitude});
              way["leisure"~"park|nature_reserve"]["name"](around:5000,{latitude},{longitude});
            );
            out body;
            >;
            out skel qt;
            """
            
            response = requests.post(
                self.overpass_url,
                data={"data": query},
                timeout=30
            )
            response.raise_for_status()
            data = response.json()
            
            places = []
            seen_names = set()
            
            if "elements" in data:
                for element in data["elements"]:
                    if "tags" in element and "name" in element["tags"]:
                        name = element["tags"]["name"]
                        # Avoid duplicates
                        if name not in seen_names:
                            places.append(name)
                            seen_names.add(name)
                            
                            if len(places) >= limit:
                                break
            
            return places[:limit]
            
        except requests.exceptions.RequestException as e:
            print(f"Overpass API error: {e}")
            return []
        except Exception as e:
            print(f"Unexpected error in PlacesAgent: {e}")
            return []
    
    def get_places_for_location(self, place_name: str, limit: int = 5) -> Optional[Dict]:
        """
        Complete workflow: geocode place and fetch tourist attractions.
        
        Args:
            place_name: Name of the place
            limit: Maximum number of places to return
            
        Returns:
            Dictionary with 'places' list and 'coordinates', or None if place not found
        """
        # First, get coordinates
        coords = self.get_coordinates(place_name)
        
        if not coords:
            return None
        
        # Then, get tourist places
        places = self.get_tourist_places(coords["lat"], coords["lon"], limit)
        
        return {
            "places": places,
            "coordinates": coords
        }
    
    def format_places_response(self, places_data: Dict, place_name: str) -> str:
        """
        Format places data into a human-readable response.
        
        Args:
            places_data: Dictionary containing places information
            place_name: Name of the place
            
        Returns:
            Formatted string response
        """
        if not places_data or not places_data.get("places"):
            return f"I couldn't find tourist attractions for {place_name} at the moment."
        
        places = places_data["places"]
        
        if not places:
            return f"I couldn't find specific tourist attractions for {place_name}."
        
        response = f"In {place_name} these are the places you can go:\n"
        for place in places:
            response += f"• {place}\n"
        
        return response.strip()

