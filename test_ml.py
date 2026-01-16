from scrapers.mercadolivre import MercadoLivreScraper

url = "https://www.mercadolivre.com.br/apple-iphone-15-128-gb-preto-distribuidor-autorizado/p/MLB1027172677"

scraper = MercadoLivreScraper()

data = scraper.scrape(url)

print("📦 Nome:", data["nome"])
print("💰 Preço:", data["preco"])
print("📦 Disponível:", data["disponibilidade"])
