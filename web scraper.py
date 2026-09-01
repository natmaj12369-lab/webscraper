import requests
from bs4 import BeautifulSoup
import csv

headers = {"User-Agent": "Mozilla/5.0"}

url = "https://books.toscrape.com/"

response = requests.get(url)

print(response.status_code)

content = response.content

soup = BeautifulSoup(content, 'html.parser')


title = soup.find_all("h3")

for t in title:
    ti = t.a["title"]
    print(ti)

rating = soup.find_all("p",class_="star-rating")

for r in rating:
    stars = r["class"][1]
    print(stars)


stock = soup.find_all("p",class_="instock availability")

for s in stock:
    availability = s.text.strip()
    print(availability)


price = soup.find_all("p",class_="price_color")

for p in price:
    cost = p.text.strip()
    print(cost)

with open("books.csv","w",newline="",encoding="utf-8-sig")as file:
    writer = csv.writer(file)
    writer.writerow(["title","rating","price","availability"])

    for t,r,p,s, in zip(title,rating,price,stock):
        ti = t.a["title"]
        stars = r["class"][1]
        cost = p.text.strip()
        availability = s.text.strip()
        writer.writerow([ti,stars,cost,availability])
print("saved to books.csv")
    