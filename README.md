# Assignment Submission Portal

## Project Description
A Flask-based web application that allows students to submit their assignments. It includes form validation, automated testing, Docker containerization, and Jenkins CI/CD automation.

## Features
- Student Name field
- Registration Number field
- Assignment Title field
- Assignment URL field
- Required field validation
- Invalid URL rejection
- JSON-based data storage
- Automated testing using pytest
- Docker and Docker Compose support
- Jenkins CI/CD pipeline

## Requirements
- Python 3
- Flask
- pytest
- Docker Desktop
- Docker Compose
- Jenkins

## Run Locally
```bash
pip install -r requirements.txt
python app.py
```
Open: http://localhost:5000

## Run Tests
```bash
python -m pytest -v
```

## Run Using Docker
Build the image:
```bash
docker build -t assignment-portal:latest .
```

Run the container:
```bash
docker run -d --name assignment-portal -p 5000:5000 -e DATA_DIR=/app/data -v assignment-data:/app/data assignment-portal:latest
```

Open: http://localhost:5000

## Run Using Docker Compose
Start the application:
```bash
docker compose up -d portal
```

Run tests:
```bash
docker compose run --rm test
```

Stop containers without deleting saved data:
```bash
docker compose down
```

Start again:
```bash
docker compose up -d portal
```

**Note:** Do not use `docker compose down -v` if you want to preserve the named volume and submitted data.

## Jenkins CI/CD Pipeline
The project uses a Jenkins pipeline configured through the `Jenkinsfile`.

Pipeline stages:
1. Build Docker Image
2. Test with Docker
3. Test with Docker Compose
4. Deploy Application

GitHub push events trigger Jenkins automatically through a configured webhook. Deployment runs only when the tests pass.

## Data Persistence
The application stores submissions in JSON format inside the configured data directory. Docker Compose uses a named volume called `assignment-data` to preserve submitted data even when containers are removed and recreated.

## GitHub Repository
https://github.com/Ezzakanwal/assignment-submission-portal
