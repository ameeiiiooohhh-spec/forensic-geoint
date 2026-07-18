import requests
NOAA_TOKEN = "ASbXERLkdPwzpMnNmwmapkjAcvUhKBwo"
BASE_URL = "https://www.ncei.noaa.gov/cdo-web/api/v2/datasets"
headers = {"token": NOAA_TOKEN}
response = requests.get(BASE_URL, headers=headers)     
data = response.json()
for item in data.get('results', []):
    print(item.get('name'), ":", item.get('id'))