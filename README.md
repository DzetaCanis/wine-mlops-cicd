# Wine cultivar prediction: CI/CD/CT pipeline (практичний проєкт №4)

Застосунок з елементом ШІ: модель RandomForest визначає сорт вина (3 класи) за 13 хімічними показниками.
Сервіс prediction'у працює як HTTP API на FastAPI.

## Цикл

pull request - webhook - збірка і тести (CI) - навчання моделі та збереження на хості (CT) - збірка образу і запуск контейнера застосунку (CD)

## Структура

| Файл | Призначення |
| `app/main.py` | HTTP API: `/health`, `/model`, `/predict` |
| `train.py` | навчання моделі, збереження `model.joblib` та `metrics.json` |
| `data/wine.csv` | дані для навчання (178 записів) |
| `tests/` | тести навчання та API (pytest) |
| `Dockerfile` | образ застосунку |
| `.github/workflows/ci.yaml` | GitHub Actions: збірка образу і тести на pull request |
| `docker-compose.yaml`, `jenkins/` | Gitea та Jenkins у контейнерах |
| `Jenkinsfile` | Jenkins Pipeline: етапи CI, CT, CD |

Модель кожної збірки зберігається на хості в `/opt/mlops/models/<pull request>-<номер збірки>`.

Перевірка GitHub Actions

Перевірка Jenkins Pipeline

Перевірка webhook