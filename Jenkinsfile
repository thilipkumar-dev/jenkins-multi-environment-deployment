pipeline {
    agent any

    parameters {
        choice(
            name: 'APP_ENV',
            choices: ['development', 'staging', 'production'],
            description: 'Select deployment environment'
        )

        string(
            name: 'APP_VERSION',
            defaultValue: '1.0.0',
            description: 'Application version'
        )
    }

    environment {
        PYTHON = 'C:\\Users\\Thilipkumar\\AppData\\Local\\Python\\pythoncore-3.15-64\\python.exe'
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Fetching application from GitHub'
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo 'Checking Python installation'
                bat '"%PYTHON%" --version'
                bat '"%PYTHON%" -m venv .venv'
                bat '.venv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }

        stage('Validate') {
            steps {
                echo 'Validating Flask application'
                bat '.venv\\Scripts\\python.exe -m compileall app.py'
                bat '.venv\\Scripts\\python.exe -c "from app import app; print(app.url_map)"'
            }
        }

        stage('Deployment Configuration') {
            steps {
                echo "Selected Environment: ${params.APP_ENV}"
                echo "Application Version: ${params.APP_VERSION}"
                echo 'Application validation completed successfully'
            }
        }
    }

    post {
        success {
            echo 'Jenkins Pipeline Completed Successfully!'
        }
        failure {
            echo 'Jenkins Pipeline Failed!'
        }
        always {
            echo 'Pipeline execution finished'
        }
    }
}