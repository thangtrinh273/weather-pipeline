#!/bin/bash

# Pre-flight validation script
# Run this before starting the pipeline to check everything is configured correctly

echo "🔍 Weather Pipeline Pre-flight Check"
echo "====================================="
echo ""

ERRORS=0

# Check 1: .env file exists
echo "1️⃣  Checking .env file..."
if [ ! -f .env ]; then
    echo "   ❌ .env file not found"
    echo "      Run: cp .env.example .env"
    ERRORS=$((ERRORS+1))
else
    echo "   ✅ .env file exists"
    
    # Check API key is set
    source .env
    if [ -z "$WEATHER_API_KEY" ] || [ "$WEATHER_API_KEY" = "your_api_key_here" ]; then
        echo "   ❌ WEATHER_API_KEY not configured in .env"
        ERRORS=$((ERRORS+1))
    else
        echo "   ✅ API key is configured"
    fi
fi
echo ""

# Check 2: Docker is installed
echo "2️⃣  Checking Docker..."
if ! command -v docker &> /dev/null; then
    echo "   ❌ Docker not installed"
    ERRORS=$((ERRORS+1))
else
    echo "   ✅ Docker is installed"
    docker --version
fi
echo ""

# Check 3: Docker Compose is available
echo "3️⃣  Checking Docker Compose..."
if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
    echo "   ❌ Docker Compose not available"
    ERRORS=$((ERRORS+1))
else
    echo "   ✅ Docker Compose is available"
    if command -v docker-compose &> /dev/null; then
        docker-compose --version
    else
        docker compose version
    fi
fi
echo ""

# Check 4: Required files exist
echo "4️⃣  Checking required files..."
REQUIRED_FILES=(
    "docker-compose.yml"
    "requirements.txt"
    "airflow/dags/orchestrator.py"
    "api-request/api_request.py"
    "api-request/insert_record.py"
    "postgres/data/airflow_init.sql"
)

for file in "${REQUIRED_FILES[@]}"; do
    if [ ! -f "$file" ]; then
        echo "   ❌ Missing: $file"
        ERRORS=$((ERRORS+1))
    fi
done

if [ $ERRORS -eq 0 ]; then
    echo "   ✅ All required files present"
fi
echo ""

# Check 5: Port availability
echo "5️⃣  Checking port availability..."
if lsof -Pi :8080 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "   ⚠️  Port 8080 is already in use (Airflow)"
    echo "      Stop the process or change the port in docker-compose.yml"
    ERRORS=$((ERRORS+1))
else
    echo "   ✅ Port 8080 is available"
fi

if lsof -Pi :5432 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "   ⚠️  Port 5432 is already in use (PostgreSQL)"
    echo "      Stop the process or change the port in docker-compose.yml"
    ERRORS=$((ERRORS+1))
else
    echo "   ✅ Port 5432 is available"
fi
echo ""

# Final summary
echo "======================================="
if [ $ERRORS -eq 0 ]; then
    echo "✅ All checks passed! You're ready to go!"
    echo ""
    echo "🚀 Start the pipeline with:"
    echo "   docker-compose up -d"
    echo ""
    echo "   Or use: make up"
    exit 0
else
    echo "❌ Found $ERRORS issue(s). Please fix them before starting."
    exit 1
fi
