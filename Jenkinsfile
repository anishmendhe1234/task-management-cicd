pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out source code'
                checkout scm
            }
        }

        stage('Build Backend Image') {
            steps {
                sh 'docker build -t task-management-backend:${BUILD_NUMBER} ./backend'
            }
        }

        stage('Build Frontend Image') {
            steps {
                sh 'docker build -t task-management-frontend:${BUILD_NUMBER} ./frontend'
            }
        }
    }
}
