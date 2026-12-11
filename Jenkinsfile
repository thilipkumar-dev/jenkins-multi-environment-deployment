pipeline {
    agent any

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
            description: 'Run automated tests before deployment'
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
                bat 'python --version'
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Automated Testing') {
            when {
                expression { params.RUN_TESTS == true }
            }
            steps {
                bat 'python -m pytest -v'
                echo 'All automated tests completed'
            }
        }

        stage('Production Approval') {
            when {
                expression { params.APP_ENV == 'production' }
            }
            steps {
                input(
                    message: 'Approve deployment to PRODUCTION?',
                    ok: 'Approve Deployment'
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

                echo "Application packaged for ${params.APP_ENV}"
            }
        }

        stage('Verify Deployment') {
            steps {
                bat """
                    if not exist "deployments\\%APP_ENV%\\app.py" exit /b 1
                    
                    if not exist "deployments\\%APP_ENV%\\deployment-info.txt" exit /b 1
                    
                    echo Deployment verification successful
                """
            }
        }

    }

    post {
        success {
            echo 'Jenkins pipeline completed successfully!'
            archiveArtifacts artifacts: 'deployments/**/*',
                             fingerprint: true
        }

        failure {
            echo 'Jenkins pipeline failed. Check console output.'
        }

        always {
            echo 'Pipeline execution completed.'
        }
    }
}
