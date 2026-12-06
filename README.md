
# Churn Pipeline — прогноз оттока абонентов

## 1. Описание проекта

Проект предназначен для прогнозирования оттока абонентов
телекоммуникационной компании.

Задача машинного обучения — определить вероятность ухода
абонента на основе его характеристик и поведения.

Используется алгоритм RandomForestClassifier.

## 2. Цель

Разработать воспроизводимый ML pipeline,
который включает:
- загрузку данных;
- предобработку;
- разделение на train/validation/test;
- обучение модели;
- оценку качества;
- сохранение артефактов.

## 3. Технологический стек

- Python 3.13
- pandas
- NumPy
- scikit-learn
- PyArrow
- DVC
- Google Drive
- Docker
- Docker Compose
- PostgreSQL
- Apache Superset
- GitHub Actions
- pytest

## 4. Структура проекта

- main.py — ML pipeline
- config.json — конфигурация
- data/ — исходные данные
- artifacts/ — результаты обучения
- tests/ — автоматические тесты
- Dockerfile — сборка контейнера
- docker-compose.yml — запуск сервисов
- metrics_store.py — сохранение метрик
- .github/workflows/ci.yml — CI/CD

## 5. Архитектура

![Architecture](architecture.png)

## 6. Установка

```bash
git clone https://github.com/katyazavr/churn-pipeline.git
cd churn-pipeline

python -m venv .venv
pip install -r requirements.txt
```

## 7. Получение данных

Настройте DVC и Google Drive remote.

```bash
dvc pull
```

## 8. Локальный запуск

```bash
python main.py
```

## 9. Запуск через Docker Compose

Создайте файл .env на основе .env.example.

```bash
docker compose up --build
```

Apache Superset:
http://localhost:8088

## 10. Тестирование

```bash
pytest -v
```

## 11. CI/CD

GitHub Actions автоматически:
- устанавливает зависимости;
- запускает pytest;
- собирает Docker-образ.

## 12. Результаты

Validation ROC-AUC: [0.9062347468889694]

Test ROC-AUC: [0.9048974648577298]

Test F1: [0.4524785687663064]

## 13. Артефакты

После выполнения pipeline создаются:
- best_model.pkl
- scaler.pkl
- features.json
- metrics.json

## 14. Дальнейшее развитие

- мониторинг качества модели;
- контроль дрейфа данных;
- автоматическое переобучение;
- сравнение алгоритмов;
- улучшение обработки признаков.

## 15. Репозиторий

https://github.com/katyazavr/churn-pipeline
