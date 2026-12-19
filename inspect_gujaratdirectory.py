print("GujaratDirectory scraper started!")

import requests
from bs4 import BeautifulSoup

url = "https://www.gujaratdirectory.com/product/fabrication.html"

response = requests.get(url, timeout=20)

print("Status Code:", response.status_code)
print("HTML Length:", len(response.text))

soup = BeautifulSoup(response.text, "html.parser")

print("Page Title:", soup.title.get_text(strip=True) if soup.title else "No title")