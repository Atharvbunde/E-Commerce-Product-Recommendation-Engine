from flask import Flask, render_template, request
from src.recommendation import RecommendationEngine

app = Flask(__name__)
engine = RecommendationEngine()

@app.route("/")
def index():
    analytics = engine.analytics()
    users = engine.users.values()
    products = engine.products.values()
    return render_template("index.html", analytics=analytics, users=users, products=products)

@app.route("/recommendations", methods=["GET", "POST"])
def recommendations():
    users = engine.users.values()
    selected_user = request.form.get("user_id", "U001")
    top_n = int(request.form.get("top_n", 6))
    recs = engine.recommend_for_user(selected_user, top_n)
    return render_template("recommendations.html", users=users, selected_user=selected_user, recs=recs)

@app.route("/similar", methods=["GET", "POST"])
def similar():
    products = engine.products.values()
    selected_product = request.form.get("product_id", "P101")
    recs = engine.similar_products(selected_product, 6)
    return render_template("similar.html", products=products, selected_product=selected_product, recs=recs)

@app.route("/category", methods=["GET", "POST"])
def category():
    categories = sorted(engine.category_map.keys())
    selected_category = request.form.get("category", categories[0])
    recs = engine.top_by_category(selected_category, 6)
    return render_template("category.html", categories=categories, selected_category=selected_category, recs=recs)

@app.route("/analytics")
def analytics():
    data = engine.analytics()
    return render_template("analytics.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)
