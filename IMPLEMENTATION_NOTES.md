# Как применить комплект к репозиторию

Этот комплект подготовлен как набор файлов для добавления/слияния с исходным
репозиторием. Он не был автоматически отправлен в GitHub.

1. Создайте ветку:
   `git checkout -b feature/final-infrastructure`
2. Скопируйте `.github/`, `tests/`, `docker-compose.yml`, `.env.example`,
   `metrics_store.py` и `docs/` в корень репозитория.
3. Добавьте строки из `requirements-additions.txt` в `requirements.txt`.
4. Добавьте содержимое `.gitignore.append` в существующий `.gitignore`.
5. В `main.py` после `save_artifacts(...)` добавьте:

   ```python
   from metrics_store import persist_metrics
   persisted = persist_metrics(metrics)
   logging.info("Метрики записаны в PostgreSQL: %s", persisted)
   ```

   Импорт можно разместить вверху файла. Без `DB_HOST` локальный запуск
   пропускает запись в БД.
6. Обновите README, используя `README_APPEND.md` как основу для разделов.
7. Настройте DVC по `docs/DVC_SETUP.md`, затем выполните `dvc add` и `dvc push`.
8. Запустите `pytest -q`, `docker compose config`, `docker compose up --build`.
9. Проверьте Superset и подключите таблицу `pipeline_metrics`.
10. После проверки закоммитьте и отправьте ветку:
    `git add . && git commit -m "Complete project infrastructure"`
    `git push -u origin feature/final-infrastructure`

## Что требует ручного действия владельца

- Google Drive Folder ID и OAuth-авторизация DVC.
- Секреты в локальном `.env`.
- Проверка, что файлы данных действительно доступны через DVC.
- Проверка Docker Compose на вашей машине.
- Применение изменений и push в GitHub.
- Официальный шаблон РТК ИТ, если он должен строго соблюдаться.
