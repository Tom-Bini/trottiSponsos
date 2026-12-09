import requests
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/List_of_companies_listed_on_Euronext_Brussels"

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
}

html = requests.get(url, headers=headers).text
response = requests.get(url, headers=headers)
print("Status:", response.status_code)
print("Length:", len(response.text))
soup = BeautifulSoup(html, "html.parser")

rows = soup.select("table.wikitable tr")
print("Rows found:", len(rows))

