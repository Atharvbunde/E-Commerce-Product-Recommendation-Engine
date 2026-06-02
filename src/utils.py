import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"

def read_csv_dict(filename):
    path = DATA_DIR / filename
    with open(path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def product_to_dict(product):
    return {
        "product_id": product.product_id,
        "name": product.name,
        "category": product.category,
        "brand": product.brand,
        "description": product.description,
        "price": product.price,
        "rating": product.rating,
        "popularity": product.popularity,
        "tags": product.tags,
    }
