```groovy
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
                sh 'set +e; docker run --name portal-test -e DATA_DIR=/tmp/test-data assignment-portal:latest python -m pytest -v --junitxml=/tmp/test-results-docker.xml; result=$?; docker cp portal-test:/tmp/test-results-docker.xml test-results-docker.xml || true; docker rm portal-test; exit $result'
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: "test-results-docker.xml"
                }
            }
        }

        stage("Test with Compose") {
            steps {
                sh "docker-compose -p assignment-submission-portal run --rm test"
            }
        }

        stage("Push to Docker Hub") {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-credentials',
                    usernameVariable: 'DOCKERHUB_USERNAME',
                    passwordVariable: 'DOCKERHUB_TOKEN'
                )]) {
                    sh '''
                        set -e
                        echo "$DOCKERHUB_TOKEN" | docker login -u "$DOCKERHUB_USERNAME" --password-stdin

                        SHORT_COMMIT=$(git rev-parse --short HEAD)
                        IMAGE="$DOCKERHUB_USERNAME/assignment-submission-portal"

                        docker tag assignment-portal:latest "$IMAGE:$SHORT_COMMIT"
                        docker push "$IMAGE:$SHORT_COMMIT"

                        docker logout
                    '''
                }
            }
        }

        stage("Deploy") {
            steps {
                sh "docker-compose -p assignment-submission-portal up -d --build portal"

                sh '''
                    set -e

                    echo "Waiting for application health check..."

                    for i in $(seq 1 60); do
                        STATUS=$(docker inspect --format='{{.State.Health.Status}}' assignment-portal 2>/dev/null || echo starting)

                        echo "Health status: $STATUS"

                        if [ "$STATUS" = "healthy" ]; then
                            echo "Application is healthy!"
                            exit 0
                        fi

                        if [ "$STATUS" = "unhealthy" ]; then
                            docker logs assignment-portal
                            exit 1
                        fi

                        sleep 2
                    done

                    echo "Health check timed out!"
                    docker logs assignment-portal
                    exit 1
                '''
            }
        }
    }
}
```