pipeline {
    agent any

    options {
        disableConcurrentBuilds()
    }

    environment {
        TAG = "${env.BRANCH_NAME}-${env.BUILD_NUMBER}"
        MODELS_ROOT = '/opt/mlops/models'
        APP_NAME = 'ml-app'
        NETWORK = 'mlops'
    }

    stages {
        stage('CI') {
            steps {
                sh 'docker build -t ml-app:$TAG .'
                sh 'docker run --rm ml-app:$TAG pytest -v'
            }
        }

        stage('CT') {
            steps {
                script {
                    // Jenkins керує Docker хостової машини, тому для -v потрібен шлях на хості.
                    // Його беремо з монтування /opt/mlops/models самого контейнера jenkins.
                    env.HOST_MODELS = sh(
                        returnStdout: true,
                        script: '''docker inspect jenkins --format '{{range .Mounts}}{{if eq .Destination "/opt/mlops/models"}}{{.Source}}{{end}}{{end}}' '''
                    ).trim()
                    env.HOST_MODEL_DIR = "${env.HOST_MODELS}/${env.TAG}"
                }
                sh 'docker run --rm -e BUILD_TAG=$TAG -v "$HOST_MODEL_DIR":/model ml-app:$TAG python train.py --out /model'
                sh 'ls -l $MODELS_ROOT/$TAG'
                sh 'cat $MODELS_ROOT/$TAG/metrics.json'
            }
        }

        stage('CD') {
            steps {
                sh 'docker rm -f $APP_NAME || true'
                sh 'docker run -d --name $APP_NAME --network $NETWORK -p 8000:8000 -v "$HOST_MODEL_DIR":/model:ro ml-app:$TAG'
                sh 'curl -fsS --retry 15 --retry-delay 2 --retry-all-errors http://$APP_NAME:8000/health'
                sh 'curl -fsS -X POST -H "Content-Type: application/json" -d @tests/sample_request.json http://$APP_NAME:8000/predict'
                // Перевірка, що працює саме контейнер з моделлю цієї збірки
                sh 'curl -fsS http://$APP_NAME:8000/model | grep -q "\\"build\\":\\"$TAG\\""'
                sh 'docker ps --filter name=$APP_NAME'
            }
        }
    }
}
