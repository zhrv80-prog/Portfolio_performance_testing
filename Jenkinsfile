pipeline {
    agent any

    parameters {
        choice(name: 'USERS', choices: ['5', '10', '20', '50'], description: 'Количество пользователей')
        choice(name: 'RUN_TIME', choices: ['30s', '1m', '5m'], description: 'Длительность теста')
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }

        stage('Start Juice Shop') {
            steps {
                sh 'docker compose up -d'
                sh 'sleep 10'  # ждём, пока приложение поднимется
            }
        }

        stage('Run Load Test') {
            steps {
                sh """
                    locust -f scenarios/user_flows.py \
                        --headless \
                        --users ${params.USERS} \
                        --spawn-rate 2 \
                        --run-time ${params.RUN_TIME} \
                        --host http://localhost:3000 \
                        --html reports/report.html \
                        --csv reports/stats
                """
            }
        }

        stage('Publish Report') {
            steps {
                archiveArtifacts artifacts: 'reports/**', fingerprint: true
            }
        }
    }

    post {
        always {
            sh 'docker compose down'
        }
    }
}