import requests
from bs4 import BeautifulSoup

url = "https://www.moneycontrol.com/news/business/markets/"
headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")
headlines = soup.find_all("h2")

for news in headlines:
    print(news.text.strip())

