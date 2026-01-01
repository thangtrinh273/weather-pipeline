# 🚀 Quick Reference Guide

## Common Commands

### Starting & Stopping
```bash
# Start everything
docker-compose up -d
# or
make up

# Stop everything
docker-compose down
# or
make down

# Restart
docker-compose restart
# or
make restart
```

### Monitoring
```bash
# View all logs
docker-compose logs -f

# View Airflow logs only
docker logs -f weather_airflow_container

# View PostgreSQL logs only
docker logs -f weather_postgres

# Check container status
docker-compose ps
```

### Database Access
```bash
# Connect to database
docker exec -it weather_postgres psql -U db_user -d weather_db

# Quick query
docker exec -it weather_postgres psql -U db_user -d weather_db -c \
  "SELECT city, temperature, time FROM dev.weather_data ORDER BY inserted_at DESC LIMIT 5;"
```

### Useful SQL Queries
```sql
-- Latest weather records
SELECT * FROM dev.weather_data ORDER BY inserted_at DESC LIMIT 10;

-- Average temperature by city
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

-- Records from today
SELECT * FROM dev.weather_data 
WHERE DATE(inserted_at) = CURRENT_DATE
ORDER BY inserted_at DESC;
```

## Airflow UI

- **URL**: http://localhost:8080
- **Username**: `admin`
- **Password**: Check `airflow/standalone_admin_password.txt` (generated on first run)

### In Airflow UI:
- **DAGs**: View all workflows
- **Graph**: See task dependencies
- **Logs**: Debug task failures
- **Admin > Variables**: Set runtime variables
- **Admin > Connections**: Configure external connections

## Configuration Files

| File | Purpose |
|------|---------|
| `.env` | Environment variables (API keys, passwords) |
| `docker-compose.yml` | Container orchestration |
| `airflow/dags/orchestrator.py` | DAG definition |
| `api-request/api_request.py` | API client |
| `api-request/insert_record.py` | Database operations |
| `requirements.txt` | Python dependencies |

## Troubleshooting

### Container won't start
```bash
# Check logs
docker-compose logs

# Remove old containers and volumes
docker-compose down -v
docker-compose up -d
```

### Airflow shows errors
```bash
# Check Airflow logs
docker logs weather_airflow_container

# Restart Airflow
docker restart weather_airflow_container
```

### Database connection issues
```bash
# Check if PostgreSQL is healthy
docker exec weather_postgres pg_isready -U db_user

# Check connection from Airflow container
docker exec weather_airflow_container \
  psql -h db -U db_user -d weather_db -c "SELECT 1;"
```

### API not returning data
```bash
# Check API key in .env
cat .env | grep WEATHER_API_KEY

# Test API manually (in container)
docker exec weather_airflow_container python3 -c \
  "from api_request import fetchWeatherData; print(fetchWeatherData())"
```

### Fresh start
```bash
# Complete reset (deletes all data!)
docker-compose down -v
docker system prune -f
docker-compose up -d
```

## Environment Variables

### Required
- `WEATHER_API_KEY`: Your WeatherStack API key
- `POSTGRES_USER`: Database username
- `POSTGRES_PASSWORD`: Database password
- `POSTGRES_DB`: Database name

### Optional
- `DEFAULT_CITY`: Default city for weather data (default: Dusseldorf)
- `POSTGRES_HOST`: Database host (default: db)
- `POSTGRES_PORT`: Database port (default: 5432)

## File Structure
```
weather_pipeline/
├── .env                    # Your configuration (DO NOT COMMIT)
├── .env.example            # Template for .env
├── .gitignore             # Git ignore rules
├── docker-compose.yml     # Container orchestration
├── requirements.txt       # Python packages
├── Makefile              # Command shortcuts
├── setup.sh              # Setup automation
├── preflight.sh          # Pre-flight checks
├── README.md             # Full documentation
├── QUICK_REFERENCE.md    # This file
├── airflow/
│   ├── dags/
│   │   └── orchestrator.py
│   └── logs/
├── api-request/
│   ├── api_request.py
│   ├── insert_record.py
│   └── config.py
└── postgres/
    └── data/
        └── airflow_init.sql
```

## Performance Tips

1. **Adjust schedule**: Edit `schedule=timedelta(hours=1)` in `orchestrator.py`
2. **Add indexes**: Already created on city, time, inserted_at
3. **Monitor API quota**: Check WeatherStack dashboard
4. **Database cleanup**: Archive old data periodically
5. **Container resources**: Adjust in Docker Desktop settings

## Security Checklist

- ✅ API keys in `.env` (not in code)
- ✅ `.env` in `.gitignore`
- ✅ Database passwords in `.env`
- ✅ Use `.env.example` as template for new setups
- ✅ Don't commit `.env` to version control
- ⚠️ For production: Use Docker secrets or vault

## Next Steps

1. Monitor first few runs in Airflow UI
2. Query database to verify data collection
3. Adjust schedule based on needs
4. Add more cities if desired
5. Set up email alerts (optional)
6. Create dashboards (Grafana/Metabase)
7. Add data transformations (DBT)

## Getting Help

- **Airflow Docs**: https://airflow.apache.org/docs/
- **WeatherStack API**: https://weatherstack.com/documentation
- **PostgreSQL Docs**: https://www.postgresql.org/docs/
- **Docker Docs**: https://docs.docker.com/

---

💡 **Pro Tip**: Bookmark this file and the README for quick access!
