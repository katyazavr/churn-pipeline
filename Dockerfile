FROM python:3.13-slim AS pipeline

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "main.py"]
FROM apache/superset:4.1.1

USER root
RUN pip install --no-cache-dir psycopg2-binary
USER superset

ENV SUPERSET_PORT=8088

CMD ["/bin/sh", "-c", "superset db upgrade && superset init && /usr/bin/run-server.sh"]