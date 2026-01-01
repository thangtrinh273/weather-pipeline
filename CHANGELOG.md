# Changelog

All notable changes to the Weather Pipeline project.

## [2.0.0] - 2026-01-01

### 🔐 Security Improvements
- **BREAKING**: Moved API keys and credentials to environment variables
- Added `.env` file support with `.env.example` template
- Created comprehensive `.gitignore` to prevent sensitive data exposure
- Implemented environment-based configuration in Docker Compose
- Added proper secret management for production readiness

### ✨ Features Added
- **Configurable city**: City can now be set via environment variable or DAG parameter
- **Enhanced data collection**: Added 10+ additional weather metrics (humidity, pressure, wind direction, feels-like, UV index, etc.)
- **Data validation**: Implemented validation layer before database insertion
- **Structured logging**: Replaced print statements with proper logging framework
- **Error handling**: Comprehensive try-catch blocks with meaningful error messages
- **Health checks**: Added container health checks for PostgreSQL and Airflow
- **Database indexes**: Created indexes on city, time, and inserted_at columns for better query performance

### 🔧 Configuration Changes
- **Schedule optimization**: Changed from 1-minute to 1-hour interval (API quota friendly)
- **Retry logic**: Added 3 retries with 5-minute delay for failed tasks
- **Timeout handling**: Set 10-second timeout for API requests
- **Separate databases**: Airflow metadata now in separate database from application data

### 📚 Documentation
- Created comprehensive README with:
  - Architecture diagram
  - Setup instructions
  - Database schema documentation
  - Troubleshooting guide
  - Sample queries
  - Project structure
- Added inline code documentation and docstrings
- Created setup script for easy onboarding
- Added Makefile with common commands

### 🏗️ Code Quality
- Switched from mock data to real API calls
- Improved code organization with config module
- Better error messages and logging
- Added data validation before insertion
- Implemented safe data extraction with defaults
- Enhanced SQL schema with NOT NULL constraints

### 🐛 Bug Fixes
- Fixed hardcoded database credentials
- Fixed hardcoded API key exposure
- Fixed missing error handling in API calls
- Fixed deprecated Airflow import warnings

### 🔄 Database Schema Updates
- Added columns: country, wind_degree, wind_dir, pressure, humidity, cloudcover, feelslike, uv_index, visibility, precip
- Added NOT NULL constraints on critical fields
- Created performance indexes
- Updated initialization SQL

### 🛠️ Developer Experience
- Added `setup.sh` script for automated setup
- Created Makefile with helpful commands
- Added docker-compose override template
- Included VS Code Python debugging support
- Better log visibility and monitoring

### 📦 Dependencies
- Added `python-dotenv` for environment variable management

## [1.0.0] - 2025-11-30

### Initial Release
- Basic weather data ingestion from WeatherStack API
- PostgreSQL database storage
- Apache Airflow orchestration
- Docker containerization
- Minimal error handling
- Mock data testing capability
