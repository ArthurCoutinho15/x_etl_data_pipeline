import json
from datetime import datetime, timedelta

import requests


class ExtractTwitterApi:
    def __init__(self):
        self.base_api_url = "https://labdados.com/2/tweets/search/recent"
        self.tweet_fields = "tweet.fields=author_id,conversation_id,created_at,id,in_reply_to_user_id,public_metrics,lang,text"
        self.user_fields = "expansions=author_id&user.fields=id,name,username,created_at"
        
    
    def format_date(self, date: datetime) -> str:
        TIME_STAMP_FORMAT = "%Y-%m-%dT%H:%M:%S.00Z"
        
        return date.strftime(TIME_STAMP_FORMAT)
    
    def query_params(self, query: str, start_time: datetime, end_time: datetime) -> str:
        start_time = self.format_date(start_time)
        end_time = self.format_date(end_time)
        
        request_url = f"{self.base_api_url}?query={query}&{self.tweet_fields}&{self.user_fields}&start_time={start_time}&end_time={end_time}"
        
        return request_url
    
    def get_request_api(self, url: str) -> dict:
        resp = requests.get(url)
        if resp.status_code != 200:
            raise RuntimeError(f"Erro na requisição: {resp.status_code} - {resp.text}")
        return resp.json()
    
    def extract_tweets(self, query_params: dict) -> list[dict]:
        url = self.query_params(
            query=query_params.get("query"), 
            start_time=query_params.get("start_time"), 
            end_time=query_params.get("end_time")
        )
        
        print(f"URL gerada: {url}")
        data = []
        
        result = self.get_request_api(url)
        data.append(result)

        count = 1
        while "next_token" in result.get("meta", {}) and count <= 10:
            next_token = result["meta"]["next_token"]
            
            url_pagination = f"{url}&next_token={next_token}"
            print(f'url #{count} | {url_pagination}')
            
            result = self.get_request_api(url_pagination)
            data.append(result)
            
            count += 1
            
        return data