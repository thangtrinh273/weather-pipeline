import requests
import os
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Get configuration from environment variables
API_KEY = os.getenv('WEATHER_API_KEY')
API_URL = os.getenv('WEATHER_API_URL', 'http://api.weatherstack.com/current')
DEFAULT_CITY = os.getenv('DEFAULT_CITY', 'Dusseldorf')

def fetchWeatherData(city=None):
    """
    Fetch weather data from WeatherStack API
    
    Args:
        city (str): City name to fetch weather for. If None, uses DEFAULT_CITY from env
    
    Returns:
        dict: Weather data from API or None if error occurs
    """
    if not API_KEY:
        logger.error("WEATHER_API_KEY not found in environment variables")
        return None
    
    query_city = city or DEFAULT_CITY
    url = f"{API_URL}?access_key={API_KEY}&query={query_city}"
    
    try:
        logger.info(f"Fetching weather data for {query_city}")
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        # Check for API errors
        if 'error' in data:
            logger.error(f"API Error: {data['error']}")
            return None
            
        logger.info(f"Successfully fetched weather data for {query_city}")
        return data
        
    except requests.exceptions.Timeout:
        logger.error(f"Timeout while fetching weather data for {query_city}")
        return None
    except requests.exceptions.RequestException as e:
        logger.error(f"Request error occurred: {e}")
        return None
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return None

def mock_fetchWeatherData():
    # Mock data for testing purposes
    return {'request': {'type': 'City','query': 'Dusseldorf, Germany','language': 'en','unit': 'm'}, 
            'location': {'name': 'Dusseldorf','country': 'Germany','region': 'Nordrhein-Westfalen','lat': '51.217','lon': '6.767','timezone_id': 'Europe/Berlin','localtime': '2025-11-28 10:49','localtime_epoch': 1764326940,'utc_offset': '1.0'},
            'current': {'observation_time': '09:49 AM','temperature': 7,'weather_code': 296,'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0017_cloudy_with_light_rain.png'],'weather_descriptions': ['Light Rain, Mist'],
            'astro': {'sunrise': '08:11 AM','sunset': '04:30 PM','moonrise': '01:30 PM','moonset': 'No moonset','moon_phase': 'First Quarter','moon_illumination': 47},
            'air_quality': {'co': '217.85','no2': '37.85','o3': '16','so2': '5.05','pm2_5': '8.45','pm10': '10.15','us-epa-index': '1','gb-defra-index': '1'},
            'wind_speed': 15,
            'wind_degree': 162,
            'wind_dir': 'SSE',
            'pressure': 1016,
            'precip': 0,
            'humidity': 93,
            'cloudcover': 75,
            'feelslike': 5,
            'uv_index': 0,
            'visibility': 4,
            'is_day': 'yes'}}
