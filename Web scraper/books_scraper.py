import pandas as pd
import requests as rq
from bs4 import BeautifulSoup as bs
from urlib.parse import urljoin
import time

mystery = []
url = "https://books.toscrape.com/catalogue/category/books/mystery_3/index.html"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
} 
while True:
    site = rq.get(url, headers=headers)
    site.encoding = "utf-8"
    soup = bs(site.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")
    for book in books:
        name = book.find("h3").find("a")["title"]
        price = float((book.find("p", class_="price_color").text).replace("£",""))
        instock = (book.find("p", class_="instock").text).strip()
        mystery.append({
            "name" : name,
            "price" : price,
            "instock" : instock
        })
    next_page = soup.find("li", class_="next")
    if  next_page is None:
        break
    next_page_relative = soup.find("li", class_="next").find("a")["href"]
    url = urljoin(url, next_page_relative)
    time.sleep(0.5)
pd.DataFrame(mystery).to_csv("mystery_books.csv", index=False, encoding="utf-8-sig", sep=";")
