from api_request import fetchWeatherData
import psycopg2
import os
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def connect_to_db():
    """Connect to PostgreSQL database using environment variables"""
    try:
        connection = psycopg2.connect(
            host=os.getenv('POSTGRES_HOST', 'db'),
            port=os.getenv('POSTGRES_PORT', '5432'),
            database=os.getenv('POSTGRES_DB', 'weather_db'),
            user=os.getenv('POSTGRES_USER', 'db_user'),
            password=os.getenv('POSTGRES_PASSWORD', 'db_password')
        )
        logger.info("Successfully connected to PostgreSQL")
        return connection
        
    except psycopg2.Error as e:
        logger.error(f"Error connecting to PostgreSQL: {e}")
        return None

def create_weather_table(connection):
    """Create weather data table if it doesn't exist with enhanced schema"""
    create_table_query = '''
            CREATE SCHEMA IF NOT EXISTS dev;
            CREATE TABLE IF NOT EXISTS dev.weather_data (
            id SERIAL PRIMARY KEY,
            city TEXT NOT NULL,
            country TEXT,
            temperature FLOAT,
            weather_description TEXT,
            wind_speed FLOAT,
            wind_degree INTEGER,
            wind_dir TEXT,
            pressure INTEGER,
            humidity INTEGER,
            cloudcover INTEGER,
            feelslike FLOAT,
            uv_index INTEGER,
            visibility INTEGER,
            precip FLOAT,
            time TIMESTAMP NOT NULL,
            inserted_at TIMESTAMP DEFAULT NOW(),
            utc_offset TEXT
        );
        
        CREATE INDEX IF NOT EXISTS idx_weather_city ON dev.weather_data(city);
        CREATE INDEX IF NOT EXISTS idx_weather_time ON dev.weather_data(time);
        CREATE INDEX IF NOT EXISTS idx_weather_inserted ON dev.weather_data(inserted_at);
    '''
    try:
        cursor = connection.cursor()
        cursor.execute(create_table_query)
        connection.commit()
        cursor.close()
        logger.info("Table and indexes created successfully")
    except psycopg2.Error as e:
        logger.error(f"Error creating table: {e}")

def validate_weather_data(weather_data):
    """Validate weather data before insertion"""
    if not weather_data:
        logger.error("Weather data is None")
        return False
        
    required_keys = ['location', 'current']
    for key in required_keys:
        if key not in weather_data:
            logger.error(f"Missing required key: {key}")
            return False
    
    location = weather_data.get('location', {})
    current = weather_data.get('current', {})
    
    if not location.get('name') or not location.get('localtime'):
        logger.error("Missing required location data")
        return False
        
    if current.get('temperature') is None:
        logger.error("Missing temperature data")
        return False
        
    return True

def insert_weather_data(connection, weather_data):
    """Insert validated weather data into database with enriched fields"""
    logger.info("Validating weather data...")
    
    if not validate_weather_data(weather_data):
        logger.error("Weather data validation failed")
        return None
    
    logger.info("Inserting weather data into database...")
    try:
        # Extract data from the API response
        location = weather_data['location']
        current = weather_data['current']
        
        insert_query = '''
            INSERT INTO dev.weather_data (
                city, country, temperature, weather_description,
                wind_speed, wind_degree, wind_dir, pressure,
                humidity, cloudcover, feelslike, uv_index,
                visibility, precip, time, utc_offset
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        '''
        
        # Safely extract data with defaults
        data = (
            location.get('name'),
            location.get('country'),
            current.get('temperature'),
            current.get('weather_descriptions', [None])[0] if current.get('weather_descriptions') else None,
            current.get('wind_speed'),
            current.get('wind_degree'),
            current.get('wind_dir'),
            current.get('pressure'),
            current.get('humidity'),
            current.get('cloudcover'),
            current.get('feelslike'),
            current.get('uv_index'),
            current.get('visibility'),
            current.get('precip'),
            location.get('localtime'),
            location.get('utc_offset')
        )
        
        cursor = connection.cursor()
        cursor.execute(insert_query, data)
        connection.commit()
        cursor.close()
        
        logger.info(f"Weather data for {location.get('name')} inserted successfully")
        return True
        
    except psycopg2.Error as e:
        logger.error(f"Database error inserting data: {e}")
        connection.rollback()
        return None
    except Exception as e:
        logger.error(f"Unexpected error inserting data: {e}")
        connection.rollback()
        return None

def main(city=None):
    """Main function to orchestrate weather data pipeline
    
    Args:
        city (str): Optional city name to fetch weather for
    """
    connection = None
    try:
        # Fetch weather data from API
        logger.info("Starting weather data pipeline")
        weather_data = fetchWeatherData(city)
        
        if not weather_data:
            logger.error("Failed to fetch weather data from API")
            raise Exception("No weather data retrieved from API")

        # Connect to database
        connection = connect_to_db()
        
        if not connection:
            logger.error("Failed to connect to database")
            raise Exception("Database connection failed")

        # Create table if it doesn't exist
        create_weather_table(connection)

        location_name = weather_data.get('location', {}).get('name', 'Unknown')
        temperature = weather_data.get('current', {}).get('temperature', 'N/A')
        logger.info(f"Weather in {location_name}: {temperature}°C")

        # Insert data into database
        result = insert_weather_data(connection, weather_data)
        
        if result:
            logger.info("Weather data pipeline completed successfully")
        else:
            logger.warning("Weather data insertion failed")
            
    except Exception as e:
        logger.error(f"An error occurred in main: {e}")
        import traceback
        traceback.print_exc()
        raise  # Re-raise to let Airflow handle the failure
    finally:
        if connection:
            connection.close()
            logger.info("Database connection closed")