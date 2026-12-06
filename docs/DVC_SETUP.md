# Настройка DVC + Google Drive

1. Установить зависимости:
   `pip install 'dvc[gdrive]'`
2. Инициализировать DVC из корня проекта:
   `dvc init`
3. Создать папку в Google Drive и скопировать её ID из URL.
4. Добавить remote:
   `dvc remote add -d storage gdrive://<GOOGLE_DRIVE_FOLDER_ID>`
5. Добавить данные:
   `dvc add data/features.parquet`
   `dvc add data/churn_truth.csv`
6. Проверить `.gitignore`: сами большие файлы данных не должны попадать в Git,
   а `.dvc`-указатели должны быть закоммичены.
7. Авторизоваться в Google Drive по инструкции DVC:
   https://dvc.org/doc/user-guide/data-management/remote-storage/google-drive
8. Отправить данные:
   `dvc push`
9. Проверить восстановление:
   `dvc pull`

Не коммитьте OAuth-токены, client secrets, пароли и локальные файлы авторизации.
Google Drive remote ID не является паролем, но доступ к данным всё равно
контролируется авторизацией Google.
