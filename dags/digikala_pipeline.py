import sys
sys.path.append("/home/siavash/airflow")

from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

from src.digikala_etl import run_etl

default_args = {
    "owner": "data-engineer",
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
        dag_id="digikala_pipeline",
        default_args=default_args,
        start_date=datetime(2026, 6, 25),
        schedule="@daily",
        catchup=False,
        description="Daily ETL pipeline for collecting Digikala mobile phone prices"
) as dag:
    fetch_task = PythonOperator(
        task_id="fetch_mobile_prices",
        python_callable=run_etl,
    )
