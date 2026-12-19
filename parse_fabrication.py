
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

BASE_URL = "https://www.gujaratdirectory.com"

# Load locally saved HTML containing multiple listings
with open("fabrication.html", "r", encoding="utf-8") as file:
    html = file.read()

soup = BeautifulSoup(html, "html.parser")

# Find all listing containers
companies = soup.select("div.result_container--right.right-1")

print("Total listing blocks found:", len(companies))

data = []

for company_block in companies:

    company = company_block.select_one(
        ".result_container--right-title a"
    )

    if not company:
        continue

    location_links = company_block.select(
        ".result_container--right-location a"
    )

    phone = company_block.select_one(
        ".result_container--right-contactno span"
    )

    description = company_block.select_one(
        ".result_container--right-desc"
    )

    record = {
        "Company Name": company.get_text(strip=True),
        "Company URL": urljoin(BASE_URL, company.get("href", "")),
        "Contact Details": company.get("title", ""),
        "City": location_links[0].get_text(strip=True)
                if len(location_links) > 0 else "",
        "Pincode": location_links[1].get_text(strip=True)
                   if len(location_links) > 1 else "",
        "Phone": phone.get_text(strip=True) if phone else "",
        "Description": description.get_text(" ", strip=True)
                       if description else ""
    }

    data.append(record)

df = pd.DataFrame(data)

df.to_csv(
    "fabrication_companies.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Total records parsed:", len(df))
print("CSV file created: fabrication_companies.csv")
print(df.head(10).to_string(index=False))
