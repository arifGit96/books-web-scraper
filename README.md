# Books to Scrape – Web Scraping & Data Cleaning

## Project Overview
A Python-based web scraping project that extracts book information from Books to Scrape, cleans the collected data using Pandas, and exports it into a structured CSV file.

## Features
- Scrapes 1,000 book records across 50 pages.
- Extracts book titles, prices, availability, ratings, and product URLs.
- Parses HTML using BeautifulSoup.
- Cleans and processes data using Pandas.
- Removes duplicate products.
- Handles missing values.
- Exports cleaned data into CSV format.

## Technologies Used
- Python
- Requests
- BeautifulSoup4
- Pandas
- Git
- GitHub

## Dataset Information

| Column | Description |
|---|---|
| Title | Book title |
| Price_GBP | Book price in GBP |
| Availability | Stock status |
| Rating | Book rating |
| Product_URL | Product webpage |

## Project Structure

```text
books-web-scraper/
├── scraper.py
├── README.md
├── requirements.txt
└── data/
    └── books_data.csv
```

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/books-web-scraper.git
cd books-web-scraper
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the Project

```bash
python scraper.py
```

The cleaned dataset is saved to `data/books_data.csv`.

## Results
- Total records: 1,000
- Pages scraped: 50
- Dataset columns: 5
- Missing values: 0

## Disclaimer
This project uses Books to Scrape, a website designed for educational web scraping practice.

## Author
Developed as a Python Web Scraping and Data Cleaning project.
