# Jenkins Multi-Environment Deployment Automation

## Project Overview
This project demonstrates an automated CI/CD pipeline using Jenkins to deploy a Python Flask application across three environments: Development, Staging, and Production.

The pipeline automates source code checkout, Python setup, dependency installation, automated testing, deployment, deployment verification, application health checks, and artifact archiving.

## Technologies Used
- Jenkins
- Python
- Flask
- Git and GitHub
- Pytest
- PowerShell
- Windows

## Project Architecture

GitHub Repository  
↓  
Jenkins Pipeline  
↓  
Python Environment Setup  
↓  
Dependency Installation  
↓  
Automated Testing (Pytest)  
↓  
Production Approval (Production only)  
↓  
Application Deployment  
↓  
Deployment Verification  
↓  
Automated Health Check  
↓  
Artifact Archiving

## Deployment Environments

### 1. Development
Automated application deployment and health verification.

### 2. Staging
Application deployment and health verification in the staging environment.

### 3. Production
Production deployment with a manual approval stage before deployment.

## Key Features
- Automated CI/CD pipeline.
- GitHub source code integration.
- Parameterized Jenkins builds.
- Multi-environment deployment.
- Automated testing using Pytest.
- Manual production approval.
- Deployment verification.
- Automated application health checks.
- Build artifact archiving.

## Project Structure

```text
jenkins-multi-environment-deployment/
│
├── config/
│   ├── development.env
│   ├── staging.env
│   └── production.env
│
├── scripts/
│   └── health_check.ps1
│
├── tests/
│   └── test_app.py
│
├── deployments/
├── app.py
├── requirements.txt
├── Jenkinsfile
└── README.md
```

## How to Run

1. Clone the repository.
2. Install Python dependencies.
3. Configure Jenkins to connect to the GitHub repository.
4. Create a Jenkins Pipeline job.
5. Configure the required build parameters.
6. Run the pipeline.
7. Select the deployment environment.
8. Monitor the Jenkins Console Output.

## Test Results

- Development deployment: Successful.
- Staging deployment: Successful.
- Production deployment: Successful.
- Automated health checks: Passed.
- Pipeline status: SUCCESS.

## Learning Outcomes

Through this project, I gained practical experience in Jenkins pipeline automation, CI/CD concepts, GitHub integration, automated testing, deployment strategies, and application health monitoring.

## Author
Thilip Kumar

## Project Screenshots

### 1. Jenkins Dashboard
![Jenkins Dashboard](screenshots/01-jenkins-dashboard.png)

### 2. Build Parameters
![Build Parameters](screenshots/02-build-parameters.png)

### 3. Development Deployment
![Development Build](screenshots/03-development-build.png)

### 4. Staging Deployment
![Staging Build](screenshots/04-staging-build.png)

### 5. Production Deployment
![Production Build](screenshots/05-production-build.png)
