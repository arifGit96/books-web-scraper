
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
from pathlib import Path
from urllib.parse import urljoin

# ==========================================
# PROJECT: BOOKS TO SCRAPE
# ==========================================

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

OUTPUT_DIR = Path("data")
OUTPUT_FILE = OUTPUT_DIR / "books_data.csv"

# Create data directory if it doesn't exist
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# HTTP request configuration
HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
}

all_books = []

# ==========================================
# STEP 1: WEB SCRAPING
# ==========================================

print("Starting web scraping...\n")

for page in range(1, 51):

    url = BASE_URL.format(page)

    print(f"Scraping page {page}...")

    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=20
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        books = soup.select("article.product_pod")

        for book in books:

            # Extract title
            title = book.h3.a["title"]

            # Extract and clean price
            raw_price = book.select_one(
                ".price_color"
            ).get_text(strip=True)

            price = float(
                raw_price.replace("Â£", "").replace("£", "")
            )

            # Extract availability
            availability = book.select_one(
                ".availability"
            ).get_text(strip=True)

            # Extract rating
            rating = book.select_one(
                ".star-rating"
            )["class"][1]

            # Extract product URL
            product_url = urljoin(
                url,
                book.h3.a["href"]
            )

            # Store extracted data
            all_books.append({
                "Title": title,
                "Price_GBP": price,
                "Availability": availability,
                "Rating": rating,
                "Product_URL": product_url
            })

        time.sleep(0.5)

    except requests.RequestException as error:
        print(f"Error scraping page {page}: {error}")
        continue

# ==========================================
# STEP 2: DATA COLLECTION REPORT
# ==========================================

print("\n========== SCRAPING REPORT ==========")

print("Total raw records:", len(all_books))

# ==========================================
# STEP 3: DATA CLEANING USING PANDAS
# ==========================================

df = pd.DataFrame(all_books)

if df.empty:
    raise RuntimeError("No books were scraped. Check your connection or website.")

# Check duplicates
print("\n========== DATA QUALITY CHECK ==========")

print("Raw records:", len(df))

print(
    "Duplicate URLs:",
    df["Product_URL"].duplicated().sum()
)

print(
    "Duplicate titles:",
    df["Title"].duplicated().sum()
)

# Remove duplicate products using URL
df = df.drop_duplicates(
    subset=["Product_URL"]
)

# Remove missing values
df = df.dropna(
    subset=[
        "Title",
        "Price_GBP",
        "Availability",
        "Rating",
        "Product_URL"
    ]
)

# Clean text columns
df["Title"] = df["Title"].str.strip()

df["Availability"] = (
    df["Availability"].str.strip()
)

df["Rating"] = (
    df["Rating"].str.strip().str.title()
)

# Ensure price is numeric
df["Price_GBP"] = pd.to_numeric(
    df["Price_GBP"],
    errors="coerce"
)

# Remove records with invalid prices
df = df.dropna(
    subset=["Price_GBP"]
)

# ==========================================
# STEP 4: EXPORT CLEANED DATA TO CSV
# ==========================================

df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8"
)

# ==========================================
# STEP 5: FINAL DATASET REPORT
# ==========================================

print("\n========== FINAL DATASET REPORT ==========")

print("Total cleaned records:", len(df))

print(
    "Missing values:",
    df.isnull().sum().sum()
)

print(
    "Duplicate product URLs:",
    df["Product_URL"].duplicated().sum()
)

print("\nRating distribution:")

print(
    df["Rating"].value_counts()
)

print("\nPrice statistics:")

print(
    df["Price_GBP"].describe()
)

print("\nFirst five records:")

print(
    df.head().to_string(index=False)
)

print("\n==========================================")
print("SCRAPING AND DATA CLEANING COMPLETED!")
print(f"CSV file saved at: {OUTPUT_FILE}")
print("==========================================")
