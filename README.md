# 🌍 Multi-Agent Tourism System

A sophisticated multi-agent AI system that helps users plan their trips by providing weather information and tourist attraction recommendations for any destination worldwide.

## 📋 Overview

This system implements a **multi-agent architecture** where a parent Tourism AI Agent orchestrates two specialized child agents:

- **🌤️ Weather Agent**: Fetches real-time weather data and forecasts
- **🗺️ Places Agent**: Discovers tourist attractions and points of interest

The system intelligently processes natural language queries to understand user intent and provides comprehensive tourism information.

## ✨ Features

- **Natural Language Processing**: Understands queries in conversational format
- **Weather Information**: Current temperature and precipitation probability
- **Tourist Attractions**: Up to 5 recommended places to visit
- **Error Handling**: Gracefully handles non-existent places with helpful messages
- **Interactive Web Interface**: Beautiful Streamlit-based UI for easy interaction
- **Conversation History**: Keeps track of previous queries

## 🏗️ Architecture

### System Components

```
┌─────────────────────────────────────┐
│   Tourism AI Agent (Parent)         │
│   - Orchestrates the system         │
│   - Processes user queries          │
│   - Coordinates child agents        │
└──────────────┬──────────────────────┘
               │
       ┌───────┴────────┐
       │                │
┌──────▼──────┐  ┌──────▼──────┐
│ Weather     │  │ Places      │
│ Agent       │  │ Agent       │
│             │  │             │
│ Open-Meteo  │  │ Nominatim + │
│ API         │  │ Overpass API│
└─────────────┘  └─────────────┘
```

### Agent Responsibilities

1. **Tourism AI Agent (Parent)**
   - Analyzes user input to determine intent
   - Coordinates Weather and Places agents
   - Formats responses in natural language
   - Handles error cases (non-existent places)

2. **Weather Agent**
   - Fetches current weather data from Open-Meteo API
   - Returns temperature and precipitation probability
   - Formats weather information for display

3. **Places Agent**
   - Geocodes place names using Nominatim API
   - Fetches tourist attractions from Overpass API
   - Returns up to 5 relevant places of interest

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd tourism
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

1. **Start the Streamlit app**
   ```bash
   streamlit run app.py
   ```

2. **Open your browser**
   - The app will automatically open at `http://localhost:8501`
   - If not, navigate to the URL shown in the terminal

3. **Start querying!**
   - Enter queries like: "I'm going to go to Bangalore, let's plan my trip"
   - The system will provide weather and/or places information based on your query

## 📖 Usage Examples

### Example 1: Planning a Trip (Places Only)
**Input:**
```
I'm going to go to Bangalore, let's plan my trip
```

**Output:**
```
In Bangalore these are the places you can go:
• Lalbagh
• Sri Chamarajendra Park
• Bangalore palace
• Bannerghatta National Park
• Jawaharlal Nehru Planetarium
```

### Example 2: Weather Information Only
**Input:**
```
I'm going to go to Bangalore, what is the temperature there
```

**Output:**
```
In Bangalore it's currently 24°C with a chance of 35% to rain.
```

### Example 3: Complete Information (Weather + Places)
**Input:**
```
I'm going to go to Bangalore, what is the temperature there? And what are the places I can visit?
```

**Output:**
```
In Bangalore it's currently 24°C with a chance of 35% to rain. And in Bangalore these are the places you can go:
• Lalbagh
• Sri Chamarajendra Park
• Bangalore palace
• Bannerghatta National Park
• Jawaharlal Nehru Planetarium
```

### Example 4: Non-existent Place
**Input:**
```
I'm going to go to Xyzabc123, what is the temperature there
```

**Output:**
```
I don't know if this place exists. Could you please check the spelling or provide more details about the location?
```

## 🔌 API Integrations

### Open-Meteo API
- **Purpose**: Weather data
- **Endpoint**: `https://api.open-meteo.com/v1/forecast`
- **Documentation**: https://open-meteo.com/en/docs
- **Rate Limits**: None (free tier)

### Nominatim API
- **Purpose**: Geocoding (place name → coordinates)
- **Endpoint**: `https://nominatim.openstreetmap.org/search`
- **Documentation**: https://nominatim.org/release-docs/develop/api/Search/
- **Rate Limits**: 1 request per second (respected in code)

### Overpass API
- **Purpose**: Tourist attractions and places of interest
- **Endpoint**: `https://overpass-api.de/api/interpreter`
- **Documentation**: https://wiki.openstreetmap.org/wiki/Overpass_API
- **Rate Limits**: Reasonable use policy

## 📁 Project Structure

```
tourism/
├── agents/
│   ├── __init__.py          # Package initialization
│   ├── weather_agent.py     # Weather Agent implementation
│   ├── places_agent.py      # Places Agent implementation
│   └── tourism_agent.py     # Parent Tourism Agent
├── app.py                   # Streamlit web application
├── requirements.txt         # Python dependencies
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

## 🧪 Testing

You can test the agents individually:

```python
from agents.tourism_agent import TourismAgent

# Initialize the agent
agent = TourismAgent()

# Test query
result = agent.process_query(
    "I'm going to go to Paris, what is the temperature there? And what are the places I can visit?",
    "Paris"
)

print(result["response"])
```

## 🎯 Key Design Decisions

1. **Multi-Agent Architecture**: Separated concerns into specialized agents for better maintainability and scalability
2. **Natural Language Processing**: Simple keyword-based intent detection (can be enhanced with NLP models)
3. **Error Handling**: Graceful degradation when APIs fail or places don't exist
4. **Rate Limiting**: Implemented rate limiting for Nominatim API to respect their usage policy
5. **User Experience**: Clean, intuitive Streamlit interface with conversation history
6. **Open Source APIs**: Used free, open-source APIs as recommended in the requirements

## 🐛 Known Limitations

1. **Place Name Extraction**: Currently uses simple pattern matching; may not work perfectly for all query formats
2. **API Dependencies**: Requires internet connection and API availability
3. **Rate Limits**: Nominatim API has a 1 request/second limit, which may cause slight delays
4. **Language Support**: Currently optimized for English queries

## 🔮 Future Enhancements

- [ ] Integration with LLM for better natural language understanding
- [ ] Caching mechanism for frequently queried places
- [ ] Support for multiple languages
- [ ] Additional information (hotels, restaurants, etc.)
- [ ] Weather forecasts for multiple days
- [ ] Interactive maps showing tourist attractions
- [ ] Export trip plans to PDF

## 📚 Additional Documentation

- **[APPROACH.md](APPROACH.md)**: Detailed explanation of approach, key decisions, and challenges
- **[DEPLOYMENT.md](DEPLOYMENT.md)**: Step-by-step deployment guide for various platforms

## 📝 License

This project is created as part of an assignment. Feel free to use and modify as needed.

## 👤 Author

Built as part of the Inkle AI Intern assignment.

## 🙏 Acknowledgments

- Open-Meteo for free weather API
- OpenStreetMap community for Nominatim and Overpass APIs
- Streamlit for the amazing web framework

---

**Note**: This system uses free, open-source APIs. Please respect their usage policies and rate limits when deploying to production.

