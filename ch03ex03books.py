import requests
import pandas as pd

url = "https://openlibrary.org/search.json"
params = {"subject": "books","limit": 20}

res = requests.get(url, params=params)
data = res.json()

df = pd.DataFrame(data["docs"])
print(df[["litle", "author_name", "firs_publish_year"]].head())

# 왜 자꾸 오류가 뜨는 거지????????

print("hello")