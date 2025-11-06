import pandas as pd
import requests


# reading the CSV file
orders = pd.read_csv("data/orders-2024-01-21.csv")
print("Initial orders")
print(orders.head())

#configuring the params and header API
params = {"base": "USD",
          "date": "2024-01-21"}
headers = {"accept": "application/json"}

#Requesting the API
response = requests.get("https://api.vatcomply.com/rates", headers=headers, params=params)

#Geting the JSON reponse
rates = response.json()['rates']

#Calculating the usd sales
orders['rate'] = orders['currency'].map(rates)
orders['usd_sales'] = orders['amount'] * orders['rate']

print("Orders with usd_sales calculated")
print(orders.head())

#Calculating the total usd sales
total_usd_sales = orders['usd_sales'].sum()
print(total_usd_sales)
