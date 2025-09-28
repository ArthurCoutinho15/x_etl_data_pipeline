from datetime import datetime, timedelta
import json

from client.twitter_api import ExtractTwitterApi



if __name__ == '__main__':
    
    twitter_api_extractor = ExtractTwitterApi()
    query_params = {
        "query": "Engenharia de Dados",
        "start_time": datetime.now() + timedelta(-7),
        "end_time": datetime.now()
    }
    data = twitter_api_extractor.extract_tweets(query_params)
    
    with open("result.json", 'w', encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
