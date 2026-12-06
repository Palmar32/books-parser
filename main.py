import asyncio
import aiohttp
import json
from bs4 import BeautifulSoup

def parse_book(html):
    soup = BeautifulSoup(html, "html.parser")
    books = []

    for card in soup.select("article.product_pod"):
        title_tag = card.select_one("h3 a")
        price_tag = card.select_one("p.price_color")
        in_stock_tag = card.select_one("p.instock.availability")

        if title_tag and price_tag and in_stock_tag:
            name = title_tag.get("title")
            href = title_tag.get("href")
            if href:
                href = f"https://books.toscrape.com/catalogue/{href}"
            price = price_tag.get_text(strip=True)
            in_stock = in_stock_tag.get_text(strip=True)
        else:
            name = None
            href = None
            price = None
            in_stock = None

        books.append({"name": name, "href": href, "price": price, "in_stock": in_stock})

    return books

async def fetch_page(session, url):
    try:
        async with session.get(url) as response:
            response.raise_for_status()
            return await response.text()
    except aiohttp.ClientError as e:
        print(f"Ошибка по клиенту: {e}, {url}")
        return None

async def main():
    urls = []
    for i in range(1, 6):
        urls.append(f"https://books.toscrape.com/catalogue/page-{i}.html")
    books_parser = {"User-Agent": "BooksParser/1.0"}
    async with aiohttp.ClientSession(headers=books_parser, timeout=aiohttp.ClientTimeout(total=10)) as session:
        tasks = []
        for url in urls:
            tasks.append(fetch_page(session, url))
        pages = await asyncio.gather(*tasks)
        all_books = []
        for page in pages:
            if page is not None:
                all_books.extend(parse_book(page))
        print(len(all_books))
        with open("books.json", "w", encoding="utf-8") as f:
            json.dump(all_books, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    asyncio.run(main())