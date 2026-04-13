# Two-Tier Web App

A simple Flask application with MySQL database.

## Setup

1. Ensure Docker and Docker Compose are installed.

2. Build and run the application:
   ```bash
   docker-compose up --build
   ```

3. Access the app:
   - Home page: http://localhost:5000/
   - DB connection test: http://localhost:5000/db

## Services

- **app**: Flask web server on port 5000
- **db**: MySQL database on port 3306

## Environment Variables

- MySQL root password: `root`
- Database name: `testdb`
