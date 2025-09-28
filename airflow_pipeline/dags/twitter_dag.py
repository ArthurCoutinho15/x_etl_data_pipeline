import sys 
sys.path.append("/home/arthur/Arthur/Projetos/airflow_etl")
from datetime import datetime, timedelta

from airflow.models import DAG 
from airflow_pipeline.operators.twitter_operator import TwitterOperator

default_args = {
    'owner': 'Arthur',
    'start_date': datetime(2025, 1, 1),
    'retries': 1
}

with DAG(
    dag_id='twitter_extraction',
    default_args=default_args,
    schedule=None,
    catchup=False,
    tags=['etl']
) as dag: 
    
    

    data_eng = TwitterOperator(
        task_id="twitter_extract",
        dag=dag,
        query_params = {
            "query": "Engenharia de Dados",
            "start_time": datetime.now() + timedelta(-7),
            "end_time": datetime.now()
        },
        output_path="engenharia_de_dados"
    )
    
    data_science = TwitterOperator(
        task_id="twitter_extract_ds",
        dag=dag,
        query_params = {
            "query": "Ciência de Dados",
            "start_time": datetime.now() + timedelta(-7),
            "end_time": datetime.now()
        },
        output_path="ciencia_de_dados"
    )
    data_eng 
    data_science
