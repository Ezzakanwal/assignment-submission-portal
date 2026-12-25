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
            }
        }
    }
}