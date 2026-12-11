pipeline {
    agent any

    environment {
        PYTHON = 'C:/Users/Thilipkumar/AppData/Local/Python/pythoncore-3.15-64/python.exe'
    }

    options {
        timestamps()
        buildDiscarder(logRotator(
            numToKeepStr: '20',
            artifactNumToKeepStr: '10'
        ))
    }

    parameters {
        choice(
            name: 'APP_ENV',
            choices: ['development', 'staging', 'production'],
            description: 'Select deployment environment'
        )

        string(
            name: 'VERSION',
            defaultValue: '1.0.0',
            description: 'Application version'
        )

        booleanParam(
            name: 'RUN_TESTS',
            defaultValue: true,
            description: 'Run automated tests'
        )
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo 'Source code checked out successfully'
            }
        }

        stage('Setup Python') {
            steps {
                bat '"%PYTHON%" --version'
                bat '"%PYTHON%" -m pip install -r requirements.txt'
            }
        }

        stage('Automated Testing') {
            when {
                expression {
                    params.RUN_TESTS == true
                }
            }
            steps {
                bat '"%PYTHON%" -m pytest -v'
                echo 'Automated tests completed successfully'
            }
        }

        stage('Production Approval') {
            when {
                expression {
                    params.APP_ENV == 'production'
                }
            }
            steps {
                input(
                    message: 'Approve production deployment?',
                    ok: 'Approve'
                )
            }
        }

        stage('Deploy Application') {
            steps {
                bat """
                    if not exist "deployments\\%APP_ENV%" mkdir "deployments\\%APP_ENV%"

                    xcopy /E /I /Y config "deployments\\%APP_ENV%\\config"

                    copy /Y app.py "deployments\\%APP_ENV%\\app.py"

                    copy /Y requirements.txt "deployments\\%APP_ENV%\\requirements.txt"

                    echo Environment: %APP_ENV% > "deployments\\%APP_ENV%\\deployment-info.txt"

                    echo Version: %VERSION% >> "deployments\\%APP_ENV%\\deployment-info.txt"

                    echo Deployment successful >> "deployments\\%APP_ENV%\\deployment-info.txt"
                """
            }
        }

        stage('Verify Deployment') {
            steps {
                bat """
                    if not exist "deployments\\%APP_ENV%\\app.py" exit /b 1

                    if not exist "deployments\\%APP_ENV%\\deployment-info.txt" exit /b 1

                    echo Deployment files verified successfully
                """
            }
        }

        stage('Automated Health Check') {
            steps {
                bat """
                    powershell -NoProfile -ExecutionPolicy Bypass -File scripts\\health_check.ps1 -PythonPath "%PYTHON%" -Environment "%APP_ENV%"
                """
            }
        }
    }

    post {
        success {
            echo 'Jenkins pipeline completed successfully!'

            archiveArtifacts(
                artifacts: 'deployments/**/*',
                fingerprint: true
            )
        }

        failure {
            echo 'Jenkins pipeline failed. Check console output.'
        }

        always {
            echo 'Pipeline execution completed.'
        }
    }
}
