# Web Scraping Program

## Prodigy InfoTech — Software Development Internship

**Task:** Task 05 — Web Scraping
**Intern:** Jerome Christopher J
**Internship:** Software Development Internship
**Organization:** Prodigy InfoTech
**Technology:** Python

---

## 📌 Project Overview

This project is a Python-based web scraping application developed as part of the Prodigy InfoTech Software Development Internship.

The program retrieves webpage content, extracts structured book information using BeautifulSoup, displays sample results, and saves the collected data into a CSV file.

---

## 🎯 Objective

The objective of this task is to practice web scraping using Python by:

* Sending an HTTP request to a webpage
* Parsing HTML content
* Extracting structured information
* Processing the extracted data
* Saving the results into a CSV file

---

## ✨ Features

* Fetches webpage content using `Requests`
* Parses HTML using `BeautifulSoup`
* Extracts book titles
* Extracts book prices
* Extracts availability information
* Displays sample scraped results
* Saves scraped data to CSV
* Handles network errors
* Handles unexpected errors

---

## 🛠️ Technologies Used

* Python 3
* Requests
* BeautifulSoup
* CSV
* HTML parsing

---

## 📂 Project Structure

```text
Task-05-Web-Scraping/
│
├── web_scraper.py
├── README.md
├── .gitignore
└── screenshots/
    ├── scraper-output.png
    └── csv-output.png
```

---

## ▶️ Installation

Install the required Python libraries:

```bash
pip install requests beautifulsoup4
```

---

## ▶️ How to Run

Run the program using:

```bash
python web_scraper.py
```

The program fetches the webpage, extracts book information, and creates:

```text
scraped_books.csv
```

---

## 🌐 Data Source

The project uses:

```text
https://books.toscrape.com/
```

The website is used for practicing web scraping.

---

## 📊 Data Extracted

The scraper collects:

| Field        | Description         |
| ------------ | ------------------- |
| Title        | Name of the book    |
| Price        | Listed book price   |
| Availability | Availability status |

---

## 💻 Example Output

```text
==================================================
             WEB SCRAPER
==================================================

Fetching webpage...
Webpage fetched successfully.

Scraped 20 books.
Data successfully saved to scraped_books.csv

Sample results:

Title: A Light in the Attic
Price: £51.77
Availability: In stock
```

---

## 📄 CSV Output

The extracted information is saved in:

```text
scraped_books.csv
```

The CSV contains columns for:

```text
title
price
availability
```

---

## 🧪 Error Handling

The program handles:

* Network/request errors
* Invalid HTTP responses
* Empty scraping results
* Unexpected runtime errors

---

## 📚 What I Learned

Through this project, I practiced:

* Making HTTP requests with Python
* HTML parsing
* Using BeautifulSoup selectors
* Extracting structured data
* Working with CSV files
* Exception handling
* Automating repetitive data collection

---

## 👨‍💻 Author

**Jerome Christopher J**

Software Development Intern
Prodigy InfoTech — 2026

---

## 📌 Internship Task

This project was developed as part of the **Prodigy InfoTech Software Development Internship — Task 05**.
