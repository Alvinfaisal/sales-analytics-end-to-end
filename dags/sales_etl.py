import sys
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator

# Menambahkan folder scripts ke Python path
sys.path.insert(0, "/opt/airflow/scripts")

# Mengimpor fungsi dari masing-masing script
from extract import extract_data
from validate import validate_data
from transform import transform_data
from load import load_to_bronze

# Pengaturan default untuk setiap task
default_args = {
    "owner": "data-engineering",
    "retries": 2,
    "retry_delay": timedelta(minutes=2),
}


# Membuat DAG
with DAG(
    dag_id="sales_analytics_pipeline",
    default_args=default_args,
    description="End-to-End Sales Analytics Pipeline",
    start_date=datetime(2026, 12, 1),
    schedule=None,
    catchup=False,
    tags=["sales", "etl", "bigquery"],
) as dag:

    # Task 1: Extract
    extract_task = PythonOperator(
        task_id="extract_data",
        python_callable=extract_data,
    )

    # Task 2: Load data mentah ke Bronze
    load_task = PythonOperator(
        task_id="load_to_bronze",
        python_callable=load_to_bronze,
    )

    # Task 3: Validate Bronze
    validate_task = PythonOperator(
        task_id="validate_data",
        python_callable=validate_data,
    )

    # Task 4: Transform Bronze menjadi Silver dan Gold
    transform_task = PythonOperator(
        task_id="transform_data",
        python_callable=transform_data,
    )

    # Mengatur urutan eksekusi task
    extract_task >> load_task >> validate_task >> transform_task
