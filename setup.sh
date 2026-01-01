#!/bin/bash

# Weather Pipeline Setup Script
# This script helps you set up the weather data pipeline

set -e

echo "🌤️  Weather Pipeline Setup"
echo "=========================="
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker Desktop first."
    echo "   Visit: https://www.docker.com/products/docker-desktop"
    exit 1
fi

# Check if Docker Compose is available
if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
    echo "❌ Docker Compose is not available. Please install it."
    exit 1
fi

echo "✅ Docker is installed"

# Check if .env file exists
if [ ! -f .env ]; then
    echo ""
    echo "📝 Creating .env file from template..."
    cp .env.example .env
    echo "✅ .env file created"
    echo ""
    echo "⚠️  IMPORTANT: Please edit .env and add your WeatherStack API key!"
    echo "   Get your free API key at: https://weatherstack.com/product"
    echo ""
    read -p "Press Enter after you've updated the .env file with your API key..."
else
    echo "✅ .env file already exists"
fi

# Validate API key is set
source .env
if [ -z "$WEATHER_API_KEY" ] || [ "$WEATHER_API_KEY" = "your_api_key_here" ]; then
    echo ""
    echo "❌ ERROR: WEATHER_API_KEY is not set in .env file"
    echo "   Please edit .env and add your WeatherStack API key"
    exit 1
fi

echo "✅ API key is configured"
echo ""

# Ask if user wants to start services
read -p "🚀 Do you want to start the services now? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo ""
    echo "🐳 Starting Docker containers..."
    echo "   This may take a few minutes on first run..."
    echo ""
    
    docker-compose up -d
    
    echo ""
    echo "✅ Services started successfully!"
    echo ""
    echo "📊 Access points:"
    echo "   - Airflow UI: http://localhost:8080"
    echo "   - PostgreSQL: localhost:5432"
    echo ""
    echo "🔐 Airflow credentials:"
    echo "   - Username: admin"
    echo "   - Password: Check ./airflow/standalone_admin_password.txt (once generated)"
    echo ""
    echo "📖 Useful commands:"
    echo "   - View logs: docker-compose logs -f"
    echo "   - Stop services: docker-compose down"
    echo "   - Restart services: docker-compose restart"
    echo "   - Connect to DB: docker exec -it weather_postgres psql -U db_user -d weather_db"
    echo ""
    echo "⏳ Airflow will take ~2 minutes to initialize. Then visit http://localhost:8080"
    echo ""
else
    echo ""
    echo "ℹ️  Setup complete! You can start services anytime with:"
    echo "   docker-compose up -d"
    echo ""
fi

echo "✨ Setup complete!"
