"""
Streamlit Web Application for Multi-Agent Tourism System
Main entry point for the user interface.
"""

import streamlit as st
import re
from typing import Optional
from agents.tourism_agent import TourismAgent

# Page configuration
st.set_page_config(
    page_title="Tourism AI Assistant",
    page_icon="🌍",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Initialize session state
if "tourism_agent" not in st.session_state:
    st.session_state.tourism_agent = TourismAgent()

if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []


def extract_place_name(user_input: str) -> Optional[str]:
    """
    Extract place name from user input using simple pattern matching.
    Looks for patterns like "going to [place]", "visit [place]", etc.
    """
    # Common patterns
    patterns = [
        r"(?:going to|visit|visiting|travel to|traveling to|trip to)\s+([A-Z][a-zA-Z\s]+?)(?:,|\.|$|\?)",
        r"([A-Z][a-zA-Z\s]+?)\s+(?:temperature|weather|places|attractions)",
    ]
    
    for pattern in patterns:
        match = re.search(pattern, user_input, re.IGNORECASE)
        if match:
            place = match.group(1).strip()
            # Filter out common words
            if place.lower() not in ["i", "the", "a", "an"]:
                return place
    
    # Fallback: look for capitalized words (likely place names)
    words = user_input.split()
    capitalized = [w for w in words if w[0].isupper() and len(w) > 2]
    if capitalized:
        return " ".join(capitalized[:3])  # Take first few capitalized words
    
    return None


def main():
    """Main application function."""
    
    # Header
    st.title("🌍 Tourism AI Assistant")
    st.markdown("""
    Welcome! I'm your AI tourism assistant. I can help you with:
    - 🌤️ **Weather information** for your destination
    - 🗺️ **Tourist attractions** and places to visit
    - 📋 **Complete trip planning** with both weather and places
    
    Just tell me where you're going and what you'd like to know!
    """)
    
    # Sidebar with examples
    with st.sidebar:
        st.header("💡 Example Queries")
        st.markdown("""
        Try these examples:
        
        **Weather only:**
        - "I'm going to go to Bangalore, what is the temperature there"
        
        **Places only:**
        - "I'm going to go to Bangalore, let's plan my trip"
        
        **Both:**
        - "I'm going to go to Bangalore, what is the temperature there? And what are the places I can visit?"
        """)
        
        st.header("ℹ️ About")
        st.markdown("""
        This is a multi-agent tourism system powered by:
        - **Open-Meteo API** for weather data
        - **Nominatim API** for geocoding
        - **Overpass API** for tourist attractions
        """)
    
    # Input section
    st.subheader("🗣️ Ask me anything about your destination")
    
    user_input = st.text_input(
        "Enter your query:",
        placeholder="e.g., I'm going to go to Bangalore, let's plan my trip",
        key="user_input"
    )
    
    col1, col2 = st.columns([1, 4])
    with col1:
        submit_button = st.button("🚀 Submit", type="primary", use_container_width=True)
    with col2:
        clear_button = st.button("🗑️ Clear History", use_container_width=True)
    
    if clear_button:
        st.session_state.conversation_history = []
        st.rerun()
    
    # Process query
    if submit_button and user_input:
        with st.spinner("🤔 Processing your request..."):
            # Extract place name
            place_name = extract_place_name(user_input)
            
            if not place_name:
                st.error("❌ I couldn't identify the place name in your query. Please mention the destination explicitly, e.g., 'I'm going to Bangalore'")
            else:
                # Process with tourism agent
                result = st.session_state.tourism_agent.process_query(user_input, place_name)
                
                # Add to conversation history
                st.session_state.conversation_history.append({
                    "input": user_input,
                    "place": place_name,
                    "output": result["response"],
                    "place_exists": result["place_exists"]
                })
                
                # Display result
                if result["place_exists"]:
                    st.success(f"📍 **Place:** {place_name}")
                    st.markdown("---")
                    st.markdown(f"**Response:**\n\n{result['response']}")
                    
                    # Show additional details in expander
                    with st.expander("📊 Additional Details"):
                        if result.get("weather_info"):
                            st.write("**Weather Data:**")
                            st.json(result["weather_info"])
                        if result.get("places_info"):
                            st.write("**Tourist Attractions:**")
                            for i, place in enumerate(result["places_info"], 1):
                                st.write(f"{i}. {place}")
                        if result.get("coordinates"):
                            st.write("**Coordinates:**")
                            st.json({
                                "latitude": result["coordinates"]["lat"],
                                "longitude": result["coordinates"]["lon"]
                            })
                else:
                    st.warning(result["response"])
    
    # Conversation history
    if st.session_state.conversation_history:
        st.markdown("---")
        st.subheader("📜 Conversation History")
        
        for i, entry in enumerate(reversed(st.session_state.conversation_history[-5:]), 1):
            with st.container():
                st.markdown(f"**Query {len(st.session_state.conversation_history) - i + 1}:**")
                st.write(f"*Input:* {entry['input']}")
                st.write(f"*Place:* {entry['place']}")
                st.write(f"*Response:* {entry['output']}")
                st.markdown("---")


if __name__ == "__main__":
    main()

