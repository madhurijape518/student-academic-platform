pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out Student Academic Platform'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'python3 -m pip install -r requirements.txt'
            }
        }

        stage('Code Quality') {
            steps {
                sh 'flake8 app tests'
            }
        }

        stage('Run Tests') {
            steps {
                sh 'pytest -v --junitxml=reports/test-results.xml'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t student-academic-platform:v1.0.0 .'
            }
        }
    }

    post {
        always {
            junit 'reports/test-results.xml'
        }
        success {
            echo 'Pipeline completed successfully!'
        }
        failure {
            echo 'Pipeline failed. Please check the logs.'
        }
    }
}
