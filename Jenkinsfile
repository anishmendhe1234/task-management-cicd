```groovy
pipeline {
    agent any

    environment {
        DOCKERHUB_REPO = 'anishmendhe12'
        K8S_NAMESPACE = 'task-management'
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Backend') {
            steps {
                sh '''
                    docker build \
                      -t ${DOCKERHUB_REPO}/task-management-backend:${BUILD_NUMBER} \
                      ./backend
                '''
            }
        }

        stage('Build Frontend') {
            steps {
                sh '''
                    docker build \
                      -t ${DOCKERHUB_REPO}/task-management-frontend:${BUILD_NUMBER} \
                      ./frontend
                '''
            }
        }

        stage('Push Images to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_TOKEN'
                )]) {
                    sh '''
                        set -e
                        trap 'docker logout >/dev/null 2>&1 || true' EXIT

                        echo "$DOCKER_TOKEN" | docker login \
                          -u "$DOCKER_USER" --password-stdin

                        docker tag ${DOCKERHUB_REPO}/task-management-backend:${BUILD_NUMBER} \
                          ${DOCKERHUB_REPO}/task-management-backend:latest

                        docker tag ${DOCKERHUB_REPO}/task-management-frontend:${BUILD_NUMBER} \
                          ${DOCKERHUB_REPO}/task-management-frontend:latest

                        docker push ${DOCKERHUB_REPO}/task-management-backend:${BUILD_NUMBER}
                        docker push ${DOCKERHUB_REPO}/task-management-backend:latest

                        docker push ${DOCKERHUB_REPO}/task-management-frontend:${BUILD_NUMBER}
                        docker push ${DOCKERHUB_REPO}/task-management-frontend:latest
                    '''
                }
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                withCredentials([file(
                    credentialsId: 'kubeconfig',
                    variable: 'KUBECONFIG'
                )]) {
                    sh '''
                        set -e

                        echo "Applying backend resources..."

                        kubectl apply -f kubernetes/backend-service.yaml \
                          -n ${K8S_NAMESPACE}

                        kubectl apply -f kubernetes/frontend-service.yml \
                          -n ${K8S_NAMESPACE}

                        echo "Applying application deployments..."

                        kubectl apply -f kubernetes/backend.yaml \
                          -n ${K8S_NAMESPACE}

                        kubectl apply -f kubernetes/frontend-dep.yml \
                          -n ${K8S_NAMESPACE}

                        echo "Updating backend image..."

                        kubectl set image deployment/backend \
                          backend=${DOCKERHUB_REPO}/task-management-backend:${BUILD_NUMBER} \
                          -n ${K8S_NAMESPACE}

                        echo "Updating frontend image..."

                        kubectl set image deployment/frontend \
                          frontend=${DOCKERHUB_REPO}/task-management-frontend:${BUILD_NUMBER} \
                          -n ${K8S_NAMESPACE}
                    '''
                }
            }
        }

        stage('Verify Deployment') {
            steps {
                withCredentials([file(
                    credentialsId: 'kubeconfig',
                    variable: 'KUBECONFIG'
                )]) {
                    sh '''
                        set -e

                        echo "Checking backend rollout..."

                        kubectl rollout status deployment/backend \
                          -n ${K8S_NAMESPACE} --timeout=180s

                        echo "Checking frontend rollout..."

                        kubectl rollout status deployment/frontend \
                          -n ${K8S_NAMESPACE} --timeout=180s

                        echo "Application pods:"

                        kubectl get pods -n ${K8S_NAMESPACE}

                        echo "Application services:"

                        kubectl get services -n ${K8S_NAMESPACE}
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: Task Management CI/CD pipeline completed!'
        }

        failure {
            echo 'FAILED: Check Jenkins Console Output.'
        }
    }
}
```
