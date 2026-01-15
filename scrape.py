import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com"
response = requests.get(url)

print(f"Status Code: {response.status_code}")

soup = BeautifulSoup(response.content, 'html.parser')

title= soup.find('title')
print(f"Page Title: {title.text}")
