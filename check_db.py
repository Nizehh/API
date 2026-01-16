from database.db import SessionLocal
from database.models import Product, PriceHistory

db = SessionLocal()

print("📦 Produtos:")
for p in db.query(Product).all():
    print(p.id, p.nome, p.url)

print("\n📈 Histórico de preços:")
for h in db.query(PriceHistory).all():
    print(h.product_id, h.preco, h.data_coleta)

db.close()
