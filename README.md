# Books Parser
Асинхронный парсер каталога `books.toscrape.com` на Python с экспортом в JSON

## Что умеет
- Одновременная загрузка страниц через `aiohttp.ClientSession` и `asyncio.gather`
- Кастомный `User-Agent` и таймаут, разбор карточек через `BeautifulSoup4`
- Обработка `aiohttp.ClientError` без падения 
- Сохранение данных в файл `books.json`

## Стек
Python 3.x, `aiohttp`, `beautifulsoup4`

## Установка и запуск
```bash
git clone https://github.com/Palmar32/books-parser.git
cd books-parser
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Пример результата (books.json)
```json
[
  {
    "name": "A Light in the Attic",
    "href": "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html",
    "price": "£51.77",
    "in_stock": "In stock"
  },
  {
    "name": "Tipping the Velvet",
    "href": "https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html",
    "price": "£53.74",
    "in_stock": "In stock"
  }
]
```