from urllib.request import urlopen
import json
API_KEY = "e5fbde0ef6ab8fb470c8aa96"
API_URL = "https://v6.exchangerate-api.com/v6/e5fbde0ef6ab8fb470c8aa96/pair/EUR/TJS"
 
amount = float(input("Enter the amount in Euros:"))
response = urlopen(API_URL).read().decode()

if not response:
    print("NOpe")

data = json.loads(response)
if data.get("result")== "success":
    rate = data ["conversion_rate"]
    converted = amount * rate 
    print(f" currency EUR to TJS:{rate}")
    print(f"{amount} EUR = {converted} TJS")
    
else:
    print("error API:", data.get("error-type"))