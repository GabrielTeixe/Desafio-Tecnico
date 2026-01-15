import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000/api/ingest"

df = pd.read_json("data/processed/inventory_2016_07.json")

payload =df.to_dict(orient="records")

response = requests.post(API_URL, json=payload)

print(response.status_code)
print(response.json())