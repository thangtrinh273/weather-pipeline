from airflow import DAG
import sys
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta


sys.path.append('/opt/airflow/api-request')
from insert_record import main

default_args = {
    'description': 'Orchestrator DAG for Weather API data pipeline',
    'start_date': datetime(2025, 11, 28),
    'catchup': False,
    'retries': 3,
    'retry_delay': timedelta(minutes=5),
    'email_on_failure': False,
    'email_on_retry': False,
}

dag = DAG(
    dag_id="weather-api-orchestrator",
    default_args=default_args,
    schedule=timedelta(hours=1),  # Run every hour instead of every minute
    tags=['weather', 'api', 'etl']
)

with dag:
    ingest_data_task = PythonOperator(
        task_id='ingest_weather_data',
        python_callable=main,
        op_kwargs={'city': None},  # Uses DEFAULT_CITY from env, can be changed to specific city
    )