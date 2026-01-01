# Weather Data Pipeline

An automated weather data pipeline that fetches weather information from WeatherStack API, stores it in PostgreSQL, and orchestrates the workflow using Apache Airflow - all containerized with Docker.

## 🏗️ Architecture

```
┌─────────────────┐
│  WeatherStack   │
│      API        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐      ┌──────────────────┐
│   Apache        │◄────►│   PostgreSQL     │
│   Airflow       │      │   Database       │
│  (Orchestrator) │      │  - weather_db    │
└─────────────────┘      │  - airflow (meta)│
                         └──────────────────┘
```

## 📋 Features

- ✅ **Automated Data Collection**: Hourly weather data ingestion from WeatherStack API
- ✅ **Containerized**: Fully dockerized with Docker Compose
- ✅ **Orchestration**: Apache Airflow with LocalExecutor for workflow management
- ✅ **Data Persistence**: PostgreSQL database with indexed schema
- ✅ **Error Handling**: Comprehensive logging, validation, and retry logic
- ✅ **Security**: Environment-based configuration for sensitive data
- ✅ **Data Enrichment**: Stores temperature, humidity, wind, pressure, and more

## 🚀 Prerequisites

- Docker Desktop (or Docker Engine + Docker Compose)
- WeatherStack API key (free tier available at https://weatherstack.com)

## 📦 Setup Instructions

### 1. Clone the Repository

```bash
cd weather_pipeline
```

### 2. Configure Environment Variables

Copy the example environment file and update with your credentials:

```bash
cp .env.example .env
```

Edit `.env` and add your WeatherStack API key:

```bash
WEATHER_API_KEY=your_actual_api_key_here
DEFAULT_CITY=Dusseldorf  # or any city you want to track
```

### 3. Start the Services

```bash
docker-compose up -d
```

This will:
- Start PostgreSQL database
- Initialize Airflow database
- Start Airflow webserver and scheduler
- Begin weather data collection

### 4. Access Airflow UI

Open your browser and navigate to:
```
http://localhost:8080
```

Default credentials (auto-generated, check logs for password):
- Username: `admin`
- Password: Check container logs or `airflow/standalone_admin_password.txt`

### 5. Monitor the Pipeline

- View DAG runs in Airflow UI
- Check logs for each task execution
- Query the database to see collected data

## 📊 Database Schema

The weather data is stored in `dev.weather_data` table:

| Column               | Type      | Description                    |
|---------------------|-----------|--------------------------------|
| id                  | SERIAL    | Primary key                    |
| city                | TEXT      | City name                      |
| country             | TEXT      | Country name                   |
| temperature         | FLOAT     | Temperature in Celsius         |
| weather_description | TEXT      | Weather condition description  |
| wind_speed          | FLOAT     | Wind speed                     |
| wind_degree         | INTEGER   | Wind direction in degrees      |
| wind_dir            | TEXT      | Wind direction (N, S, E, W)    |
| pressure            | INTEGER   | Atmospheric pressure           |
| humidity            | INTEGER   | Humidity percentage            |
| cloudcover          | INTEGER   | Cloud coverage percentage      |
| feelslike           | FLOAT     | Feels-like temperature         |
| uv_index            | INTEGER   | UV index                       |
| visibility          | INTEGER   | Visibility distance            |
| precip              | FLOAT     | Precipitation                  |
| time                | TIMESTAMP | Observation time               |
| inserted_at         | TIMESTAMP | Record insertion time          |
| utc_offset          | TEXT      | UTC offset                     |

**Indexes:**
- `idx_weather_city` on `city`
- `idx_weather_time` on `time`
- `idx_weather_inserted` on `inserted_at`

## 🔧 Configuration

### Change Collection Frequency

Edit `airflow/dags/orchestrator.py`:

```python
schedule=timedelta(hours=1)  # Change to desired interval
```

### Change Target City

Option 1: Update `.env` file:
```bash
DEFAULT_CITY=Berlin
```

Option 2: Modify DAG to specify city:
```python
ingest_data_task = PythonOperator(
    task_id='ingest_weather_data',
    python_callable=main,
    op_kwargs={'city': 'Berlin'},
)
```

### Add Multiple Cities

Create multiple tasks in the DAG:

```python
cities = ['Berlin', 'Munich', 'Hamburg']
for city in cities:
    PythonOperator(
        task_id=f'ingest_{city.lower()}',
        python_callable=main,
        op_kwargs={'city': city},
    )
```

## 🗄️ Database Access

Connect to PostgreSQL:

```bash
docker exec -it weather_postgres psql -U db_user -d weather_db
```

Sample queries:

```sql
-- View recent weather data
SELECT city, temperature, weather_description, time 
FROM dev.weather_data 
ORDER BY inserted_at DESC 
LIMIT 10;

-- Get average temperature by city
SELECT city, AVG(temperature) as avg_temp, COUNT(*) as readings
FROM dev.weather_data
GROUP BY city;

-- Daily temperature trends
SELECT DATE(time) as date, 
       MIN(temperature) as min_temp,
       MAX(temperature) as max_temp,
       AVG(temperature) as avg_temp
FROM dev.weather_data
WHERE city = 'Dusseldorf'
GROUP BY DATE(time)
ORDER BY date DESC;
```

## 🛠️ Troubleshooting

### API Key Issues
- Verify your API key in `.env` file
- Check API quota at WeatherStack dashboard
- Review Airflow task logs for API error messages

### Database Connection Issues
- Ensure PostgreSQL container is healthy: `docker ps`
- Check connection settings in `.env`
- Review database logs: `docker logs weather_postgres`

### Airflow Issues
- Check Airflow logs: `docker logs weather_airflow_container`
- Verify DAG is active in Airflow UI
- Check task logs for detailed error messages

### Restart Services
```bash
docker-compose down
docker-compose up -d
```

### Clean Reset
```bash
docker-compose down -v  # WARNING: This deletes all data
docker-compose up -d
```

## 📁 Project Structure

```
weather_pipeline/
├── airflow/
│   ├── dags/
│   │   └── orchestrator.py      # Airflow DAG definition
│   └── logs/                    # Airflow execution logs
├── api-request/
│   ├── api_request.py           # Weather API client
│   └── insert_record.py         # Database operations
├── postgres/
│   └── data/
│       └── airflow_init.sql     # PostgreSQL initialization
├── .env                         # Environment variables (gitignored)
├── .env.example                 # Environment template
├── .gitignore                   # Git ignore rules
├── docker-compose.yml           # Docker services configuration
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🔐 Security Notes

- **Never commit `.env` file** to version control
- API keys and passwords are stored in environment variables
- Use `.env.example` as a template for new setups
- Consider using Docker secrets for production deployments

## 📈 Future Enhancements

- [ ] Add data quality checks and monitoring
- [ ] Implement email alerts on failures
- [ ] Add data transformation layer (DBT)
- [ ] Create visualization dashboard (Grafana/Metabase)
- [ ] Add unit and integration tests
- [ ] Support for multiple weather APIs
- [ ] Historical data backfill capability
- [ ] Add data retention policies

## 📝 License

This project is for educational purposes.

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

## 📧 Support

For issues related to:
- **WeatherStack API**: https://weatherstack.com/documentation
- **Apache Airflow**: https://airflow.apache.org/docs/
- **PostgreSQL**: https://www.postgresql.org/docs/
