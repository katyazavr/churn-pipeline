"""Optional PostgreSQL persistence for pipeline metrics."""
import os
import psycopg2


def persist_metrics(metrics):
    """Write one metrics record when DB_HOST is configured; otherwise skip."""
    host = os.getenv("DB_HOST")
    if not host:
        return False

    conn = psycopg2.connect(
        host=host,
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "churn"),
        user=os.getenv("DB_USER", "churn"),
        password=os.getenv("DB_PASSWORD", ""),
        connect_timeout=10,
    )
    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS pipeline_metrics (
                        id BIGSERIAL PRIMARY KEY,
                        created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
                        val_auc DOUBLE PRECISION NOT NULL,
                        test_auc DOUBLE PRECISION NOT NULL,
                        test_f1 DOUBLE PRECISION NOT NULL
                    )
                """)
                cur.execute("""
                    INSERT INTO pipeline_metrics (val_auc, test_auc, test_f1)
                    VALUES (%s, %s, %s)
                """, (
                    float(metrics["val_auc"]),
                    float(metrics["test_auc"]),
                    float(metrics["test_f1"]),
                ))
    finally:
        conn.close()
    return True
