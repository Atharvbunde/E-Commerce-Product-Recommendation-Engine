from src.recommendation import RecommendationEngine

def main():
    engine = RecommendationEngine()

    while True:
        print("\n===== E-Commerce Product Recommendation Engine =====")
        print("1. Recommend products for user")
        print("2. Find similar products")
        print("3. Show top products by category")
        print("4. Show analytics")
        print("5. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            user_id = input("Enter user ID like U001: ").strip()
            recommendations = engine.recommend_for_user(user_id, 5)
            print("\nTop Recommendations:")
            for item in recommendations:
                print(f"{item['product_id']} | {item['name']} | Score: {item['score']}")

        elif choice == "2":
            product_id = input("Enter product ID like P101: ").strip()
            similar = engine.similar_products(product_id, 5)
            print("\nSimilar Products:")
            for item in similar:
                print(f"{item['product_id']} | {item['name']} | Score: {item['score']}")

        elif choice == "3":
            category = input("Enter category: ").strip()
            products = engine.top_by_category(category, 5)
            print("\nTop Category Products:")
            for item in products:
                print(f"{item['product_id']} | {item['name']} | Rating: {item['rating']}")

        elif choice == "4":
            print(engine.analytics())

        elif choice == "5":
            print("Thank you!")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
