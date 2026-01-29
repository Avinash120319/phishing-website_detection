import requests

url = "http://127.0.0.1:8000/predict"
params = {
    "url": "http://secure-login-paypal.com"
}

response = requests.post(url, params=params)
print(response.json())
