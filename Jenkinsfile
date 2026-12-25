pipeline {
    agent any
    stages {
        stage("Build") {
            steps {
                sh "docker build -t assignment-portal:latest ."
            }
        }
        stage("Test with Docker") {
            steps {
                sh "docker run --rm -e DATA_DIR=/tmp/test-data assignment-portal:latest python -m pytest -v"
            }
        }
        stage("Test with Compose") {
            steps {
                sh "docker-compose -p assignment-submission-portal run --rm test"
            }
        }
        stage("Deploy") {
            steps {
                sh "docker-compose -p assignment-submission-portal up -d --build portal"
            }
        }
    }
}
