# website 1 - example_scraper

import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://example.com"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

print("Website Title:")
print(soup.title.text)

print("\nParagraphs on the page:")
for p in soup.find_all("p"):
    print(p.text)


import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://books.toscrape.com/"

# Send request
response = requests.get(url)

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Find all books
books = soup.find_all("article", class_="product_pod")

# Extract title and price
for book in books:
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    print("Title:", title)
    print("Price:", price)
    print("-" * 40)
