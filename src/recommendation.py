from dataclasses import dataclass
from collections import defaultdict
import heapq
from .utils import read_csv_dict, product_to_dict

@dataclass
class Product:
    product_id: str
    name: str
    category: str
    brand: str
    description: str
    price: float
    rating: float
    popularity: int
    tags: str

@dataclass
class User:
    user_id: str
    name: str
    preferred_categories: list

class RecommendationEngine:
    """
    DSA concepts used:
    1. HashMap/Dictionary for O(1) product and user lookup.
    2. Lists/Arrays for storing product and interaction records.
    3. Sorting for ranking products by score.
    4. Priority Queue/Heap for selecting Top-N recommendations.
    5. Set operations for fast filtering of purchased products.
    """

    def __init__(self):
        self.products = {}
        self.users = {}
        self.interactions = []
        self.user_events = defaultdict(list)
        self.category_map = defaultdict(list)
        self.load_data()

    def load_data(self):
        for row in read_csv_dict("products.csv"):
            product = Product(
                product_id=row["product_id"],
                name=row["name"],
                category=row["category"],
                brand=row["brand"],
                description=row["description"],
                price=float(row["price"]),
                rating=float(row["rating"]),
                popularity=int(row["popularity"]),
                tags=row["tags"],
            )
            self.products[product.product_id] = product
            self.category_map[product.category].append(product)

        for row in read_csv_dict("users.csv"):
            user = User(
                user_id=row["user_id"],
                name=row["name"],
                preferred_categories=row["preferred_categories"].split("|"),
            )
            self.users[user.user_id] = user

        for row in read_csv_dict("interactions.csv"):
            row["weight"] = int(row["weight"])
            self.interactions.append(row)
            self.user_events[row["user_id"]].append(row)

    def get_purchased_products(self, user_id):
        return {
            event["product_id"]
            for event in self.user_events.get(user_id, [])
            if event["event"] == "purchase"
        }

    def score_product_for_user(self, user_id, product):
        user = self.users.get(user_id)
        score = 0.0

        # Base product quality score
        score += product.rating * 10
        score += min(product.popularity / 20, 25)

        # Preferred category score
        if user and product.category in user.preferred_categories:
            score += 30

        # User interaction based score
        for event in self.user_events.get(user_id, []):
            interacted_product = self.products.get(event["product_id"])
            if not interacted_product:
                continue

            if product.category == interacted_product.category:
                score += event["weight"] * 5
            if product.brand == interacted_product.brand:
                score += event["weight"] * 3

            common_tags = set(product.tags.lower().split(",")) & set(interacted_product.tags.lower().split(","))
            score += len(common_tags) * event["weight"] * 2

        return round(score, 2)

    def recommend_for_user(self, user_id, top_n=6):
        purchased = self.get_purchased_products(user_id)
        heap = []

        for product in self.products.values():
            if product.product_id in purchased:
                continue

            score = self.score_product_for_user(user_id, product)
            heapq.heappush(heap, (-score, product.product_id))

        recommendations = []
        for _ in range(min(top_n, len(heap))):
            negative_score, product_id = heapq.heappop(heap)
            product = self.products[product_id]
            item = product_to_dict(product)
            item["score"] = abs(negative_score)
            recommendations.append(item)

        return recommendations

    def similar_products(self, product_id, top_n=6):
        seed = self.products.get(product_id)
        if not seed:
            return []

        scored = []
        seed_tags = set(seed.tags.lower().split(","))

        for product in self.products.values():
            if product.product_id == product_id:
                continue

            product_tags = set(product.tags.lower().split(","))
            common_tags = len(seed_tags & product_tags)

            score = 0
            if product.category == seed.category:
                score += 40
            if product.brand == seed.brand:
                score += 20
            score += common_tags * 15
            score += product.rating * 5
            score += min(product.popularity / 50, 10)

            item = product_to_dict(product)
            item["score"] = round(score, 2)
            scored.append(item)

        return sorted(scored, key=lambda x: x["score"], reverse=True)[:top_n]

    def top_by_category(self, category, top_n=6):
        products = self.category_map.get(category, [])
        ranked = sorted(
            products,
            key=lambda p: (p.rating, p.popularity),
            reverse=True
        )[:top_n]
        return [product_to_dict(p) for p in ranked]

    def analytics(self):
        category_count = {}
        for product in self.products.values():
            category_count[product.category] = category_count.get(product.category, 0) + 1

        popular = sorted(
            [product_to_dict(p) for p in self.products.values()],
            key=lambda x: x["popularity"],
            reverse=True
        )[:8]

        return {
            "total_products": len(self.products),
            "total_users": len(self.users),
            "total_interactions": len(self.interactions),
            "category_count": category_count,
            "popular_products": popular,
        }
