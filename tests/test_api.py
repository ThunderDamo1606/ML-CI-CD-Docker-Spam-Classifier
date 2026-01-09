"""
API Test Script
---------------
Sends sample request to API
"""

import requests

url = "http://localhost:5000/predict"

data = {
    "msg": "Congratulations you won free prize"
}

res = requests.post(url, json=data)

print("Response:", res.json())
