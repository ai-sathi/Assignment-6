import json
import time
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/"

headers = {
    "User-Agent": "FlyRankAssignmentBot/1.0 (Educational Purpose)"
}

books = []

next_page = BASE_URL

while next_page:
    print(f"Scraping: {next_page}")

    response = requests.get(next_page, headers=headers)

    if response.status_code != 200:
        print("Failed to fetch page.")
        break

    soup = BeautifulSoup(response.text, "html.parser")

    articles = soup.find_all("article", class_="product_pod")

    for article in articles:

        title = article.h3.a["title"]

        price = article.find("p", class_="price_color").text.strip()
        


        price = "".join(ch for ch in price if ch.isdigit() or ch == ".")

        price = float(price)

        availability = (
            article.find("p", class_="instock availability")
            .text.strip()
        )

        rating = article.p["class"][1]

        books.append({
            "title": title,
            "price": price,
            "availability": availability,
            "rating": rating
        })

    next_button = soup.find("li", class_="next")

    if next_button:
        href = next_button.a["href"]
        next_page = urljoin(next_page, href)
    else:
        next_page = None

    # Rate limiting
    time.sleep(1)

with open("books.json", "w", encoding="utf-8") as f:
    json.dump(books, f, indent=4, ensure_ascii=False)

print(f"\nScraped {len(books)} books.")
print("Saved to books.json")