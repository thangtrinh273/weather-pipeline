.PHONY: help setup up down restart logs logs-airflow logs-db clean db-connect test

help: ## Show this help message
	@echo '📋 Available commands:'
	@echo ''
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

setup: ## Run initial setup script
	@./setup.sh

up: ## Start all services
	@echo "🚀 Starting services..."
	@docker-compose up -d
	@echo "✅ Services started!"
	@echo "   Airflow UI: http://localhost:8080"

down: ## Stop all services
	@echo "🛑 Stopping services..."
	@docker-compose down
	@echo "✅ Services stopped"

restart: ## Restart all services
	@echo "🔄 Restarting services..."
	@docker-compose restart
	@echo "✅ Services restarted"

logs: ## View logs from all services
	@docker-compose logs -f

logs-airflow: ## View Airflow logs
	@docker logs -f weather_airflow_container

logs-db: ## View PostgreSQL logs
	@docker logs -f weather_postgres

clean: ## Stop services and remove all data (WARNING: destructive)
	@echo "⚠️  WARNING: This will delete all data!"
	@read -p "Are you sure? (yes/no): " confirm && [ "$$confirm" = "yes" ]
	@docker-compose down -v
	@echo "✅ All services and data removed"

db-connect: ## Connect to PostgreSQL database
	@docker exec -it weather_postgres psql -U db_user -d weather_db

db-query: ## Run a sample query to view recent weather data
	@docker exec -it weather_postgres psql -U db_user -d weather_db -c "SELECT city, temperature, weather_description, time FROM dev.weather_data ORDER BY inserted_at DESC LIMIT 10;"

build: ## Rebuild containers
	@echo "🔨 Rebuilding containers..."
	@docker-compose build
	@echo "✅ Build complete"

status: ## Show status of all containers
	@docker-compose ps

test-api: ## Test the API connection locally
	@echo "🧪 Testing API connection..."
	@cd api-request && python3 -c "from api_request import fetchWeatherData; import json; data = fetchWeatherData(); print(json.dumps(data, indent=2) if data else 'Failed to fetch data')"
