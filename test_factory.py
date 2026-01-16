from scrapers.scraper_factory import ScraperFactory

urls = [
    "https://www.amazon.com.br/dp/EXEMPLO",
    "https://www.mercadolivre.com.br/EXEMPLO",
    "https://shopee.com.br/EXEMPLO",
]

for url in urls:
    scraper = ScraperFactory.get_scraper(url)
    print(url, "->", scraper.__class__.__name__)
