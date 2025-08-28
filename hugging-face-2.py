import requests
from config_2 import HF_API_KEY

url = 'https://api-inference.huggingface.co/models/distilbert-base-uncased'
headers = {
    'Authorization' : f"Bearer {HF_API_KEY}"}
text = "I hate playing cricket!"

response = requests.post(url, headers=headers, json={'inputs': text})
if response.status_code == 200:
    result = response.json()
    print(f"Sentiment: {result[0]['label']} with confidence score : {result[0]['score']}")
   
else:
    print(f"Error!!: {response.status_code}")       
    