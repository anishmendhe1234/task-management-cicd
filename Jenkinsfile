
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Images') {
            steps {
                sh '''
                    docker build -t task-management-backend:${BUILD_NUMBER} ./backend
                    docker build -t task-management-frontend:${BUILD_NUMBER} ./frontend
                '''
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'USER',
                    passwordVariable: 'TOKEN'
                )]) {
                    sh '''
                        echo "$TOKEN" | docker login -u "$USER" --password-stdin

                        docker tag task-management-backend:${BUILD_NUMBER} ${USER}/task-management-backend:latest
                        docker tag task-management-frontend:${BUILD_NUMBER} ${USER}/task-management-frontend:latest

                        docker push ${USER}/task-management-backend:latest
                        docker push ${USER}/task-management-frontend:latest

                        docker logout
                    '''
                }
            }
        }
    }
}

