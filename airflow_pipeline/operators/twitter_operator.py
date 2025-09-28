import json 
import os
from datetime import datetime

from airflow.models import BaseOperator 

from src.client.twitter_api import ExtractTwitterApi


class TwitterOperator(BaseOperator):
    
    template_fields = ["query_params", "output_path"]
    
    def __init__(self, query_params: dict, output_path: str, **kwargs):
        super().__init__(**kwargs) 
        self.query_params = query_params
        self.output_path = output_path
    
    def execute(self, context):
        twitter_api_extractor = ExtractTwitterApi()

        data = twitter_api_extractor.extract_tweets(self.query_params)
        
        output_dir = f"/home/arthur/Arthur/Projetos/airflow_etl/data/{self.output_path}"
        os.makedirs(output_dir, exist_ok=True)
        
        with open(f"{output_dir}/{self.output_path}.json", 'w', encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)