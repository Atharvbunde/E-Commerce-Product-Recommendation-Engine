# E-Commerce Product Recommendation Engine

A DSA-based e-commerce recommendation system with a modern Flask dashboard.  
This project recommends products using user activity, product category, ratings, popularity, search/cart/purchase history, and similarity scoring.

## Author

**Atharv Bunde**  
Mentor: **Umesh Yadav**

## Project Objective

Build an end-to-end recommendation engine that helps users discover relevant products quickly, similar to recommendation sections used by Amazon, Flipkart, Myntra, Netflix-style platforms, and other online shopping apps.

## Features

- Personalized product recommendations
- Similar product finder
- Category-wise top products
- User purchase/search/cart based scoring
- Product popularity and rating-based ranking
- HashMap based fast lookup
- Priority Queue / Heap for Top-N recommendations
- Sorting based ranking
- Modern Flask dashboard
- Analytics charts using Chart.js
- CLI mode and web dashboard mode

## DSA Concepts Used

| DSA Concept | Use in Project |
|---|---|
| HashMap / Dictionary | Fast lookup of users, products, and category mapping |
| Arrays / Lists | Store product and user interaction data |
| Sorting | Rank products by score, rating, and popularity |
| Priority Queue / Heap | Extract Top-N recommended products efficiently |
| Set | Filter already purchased products |
| Similarity Scoring | Match product category, brand, and tags |

## Workflow

```text
Product Data + User Data
        ↓
Search / Cart / Purchase History
        ↓
Similarity and Relevance Score
        ↓
Ranking using Sorting + Priority Queue
        ↓
Top Product Recommendations
```

## Folder Structure

```text
E-Commerce-Product-Recommendation-Engine/
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── products.csv
│   ├── users.csv
│   └── interactions.csv
│
├── src/
│   ├── recommendation.py
│   ├── similarity.py
│   ├── ranking.py
│   └── utils.py
│
├── templates/
│   ├── layout.html
│   ├── index.html
│   ├── recommendations.html
│   ├── similar.html
│   ├── category.html
│   └── analytics.html
│
├── static/
│   ├── css/style.css
│   └── js/charts.js
│
├── outputs/
├── docs/
└── images/
```

## Installation

### 1. Open project folder

```bash
cd E-Commerce-Product-Recommendation-Engine
```

### 2. Create virtual environment

Windows:

```bash
py -m venv venv
venv\Scripts\activate
```

If `py` does not work, try:

```bash
python -m venv venv
venv\Scripts\activate
```

Mac/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install requirements

```bash
pip install -r requirements.txt
```

## How to Run Dashboard

```bash
python app.py
```

Open this in browser:

```text
http://127.0.0.1:5000
```

## How to Run CLI Version

```bash
python main.py
```

## Dashboard Pages

- `/` - Main dashboard
- `/recommendations` - Personalized user recommendations
- `/similar` - Similar product recommendation
- `/category` - Category-wise top products
- `/analytics` - Analytics charts

## Sample Users

```text
U001 - Atharv
U002 - Rahul
U003 - Sneha
U004 - Priya
U005 - Amit
```

## Sample Product IDs

```text
P101 - Wireless Gaming Mouse
P102 - Mechanical Keyboard
P301 - Python Programming Book
P302 - DSA Interview Guide
P402 - Yoga Mat
```

## Screenshots to Add

# Dashboard Screenshots

## Main Dashboard

![Dashboard](images/dashboard.png)

---

## User Recommendations

![User Recommendations](images/user-recommendations.png)

---

## Similar Products

![Similar Products](images/similar-products.png)

---

## Category-wise Recommendations

![Category Products](images/category-products.png)

---

## Popular Products Analytics

![Popular Products](images/Popular_Product.png)

---

## Analytics Dashboard

![Analytics](images/analytics.png)


👨‍💻 Developed By

Atharv Bunde

🎓 Mentor

Umesh Yadav

🔗 Connect

GitHub: https://github.com/Atharvbunde

LinkedIn: https://www.linkedin.com/feed/update/urn:li:ugcPost:7467642658971144192/
