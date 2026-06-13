pipeline {
    agent any

    environment {
        APP_SERVER = 'ec2-user@54.242.62.162'
        APP_DIR    = '/home/ubuntu/flask-app'
    }

    stages {

        stage('Checkout Code') {
            steps {
                echo '===> Pulling latest code from GitHub...'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                echo '===> Setting up Python environment...'
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                echo '===> Running automated tests...'
                sh '''
                    . venv/bin/activate
                    pytest test_app.py -v
                '''
            }
        }

        stage('Deploy to App Server') {
            steps {
                echo '===> Copying code to Flask App Server...'
                sh '''
                    scp -o StrictHostKeyChecking=no -r \
                        app.py requirements.txt \
                        ${APP_SERVER}:${APP_DIR}/
                '''
                echo '===> Starting Flask app on App Server...'
                sh '''
                    ssh -o StrictHostKeyChecking=no ${APP_SERVER} "
                        cd ${APP_DIR}
                        python3 -m venv venv
                        . venv/bin/activate
                        pip install -r requirements.txt
                        pkill -f 'python3 app.py' || true
                        sleep 2
                        nohup python3 app.py > app.log 2>&1 &
                        sleep 3
                        curl http://localhost:5000/health
                    "
                '''
            }
        }
    }

    post {
        success {
            echo '✅ SUCCESS! App is live on your AWS server!'
        }
        failure {
            echo '❌ FAILED! Check the red stage above for the error.'
        }
    }
}
