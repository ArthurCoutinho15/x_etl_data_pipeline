import requests 
import json 

url = "https://labdados.com/2/tweets/search/recent?query=Engenharia de Dados&tweet.fields=author_id,conversation_id,created_at,id,in_reply_to_user_id,public_metrics,lang,text&expansions=author_id&user.fields=id,name,username,created_at&start_time=2025-09-26T18:16:37.00Z&end_time=2025-09-27T18:16:37.00Z"

response = requests.get(url).json()

print(response.get("meta")["next_token"])

with open("result.json", 'w', encoding="utf-8") as f:
        json.dump(response, f, ensure_ascii=False, indent=1)
