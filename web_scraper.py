"""
Web Scraping Program

Prodigy InfoTech - Software Development Internship
Task 05: Web Scraping

This program extracts structured information from a webpage
using Requests and BeautifulSoup and saves the results
to a CSV file.
"""

import csv
import requests
from bs4 import BeautifulSoup


URL = "https://books.toscrape.com/"
OUTPUT_FILE = "scraped_books.csv"


def fetch_page(url):
    """Fetch webpage content."""

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    return response.text


def scrape_books(html):
    """Extract book information from the webpage."""

    soup = BeautifulSoup(html, "html.parser")

    books = []

    for article in soup.select("article.product_pod"):

        title_element = article.select_one("h3 a")
        price_element = article.select_one(".price_color")
        availability_element = article.select_one(
            ".availability"
        )

        title = title_element.get("title", "").strip()
        price = price_element.get_text(strip=True)
        availability = availability_element.get_text(
            " ", strip=True
        )

        books.append({
            "title": title,
            "price": price,
            "availability": availability
        })

    return books


def save_to_csv(books, filename):
    """Save scraped data to a CSV file."""

    with open(
        filename,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        fieldnames = [
            "title",
            "price",
            "availability"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(books)


def main():
    """Run the web scraper."""

    print("=" * 50)
    print("             WEB SCRAPER")
    print("=" * 50)

    try:
        print("\nFetching webpage...")

        html = fetch_page(URL)

        print("Webpage fetched successfully.")

        books = scrape_books(html)

        if not books:
            print("\nNo book data found.")
            return

        print(f"\nScraped {len(books)} books.")

        save_to_csv(books, OUTPUT_FILE)

        print(
            f"Data successfully saved to "
            f"{OUTPUT_FILE}"
        )

        print("\nSample results:")

        for book in books[:5]:
            print(
                f"\nTitle: {book['title']}"
                f"\nPrice: {book['price']}"
                f"\nAvailability: {book['availability']}"
            )

    except requests.RequestException as error:
        print(f"\nNetwork error: {error}")

    except Exception as error:
        print(f"\nUnexpected error: {error}")


if __name__ == "__main__":
    main()