import requests
from bs4 import BeautifulSoup
import csv

headers = {"User-Agent": "Mozilla/5.0"}

respones = requests.get("http://quotes.toscrape.com/",headers=headers)

print(respones.status_code)

soup = BeautifulSoup(respones.text,'html.parser')

quotes = soup.find_all('div',class_='quote')

for quote in quotes:
    text = quote.find('span',class_='text').text
    author = quote.find('small',class_='author').text
    tags = []
    for tag in quote.find_all('a',class_='tag'):
        tags.append(tag.text)
    print(text,'\n-',author)    
    print("tags:",",".join(tags),'\n')

with open('quotes.csv','w',newline='',encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['quote','Author','tags'])
        for quote in quotes:
            text = quote.find('span', class_='text').text
            author = quote.find('small', class_='author').text
            tags = []
        for tag in quote.find_all('a', class_='tag'):
                tags.append(tag.text)
                writer.writerow([text, author, ", ".join(tags)])
print("Done! csv file is ready")