Overview

This is a Python web scraping project that collects book information from Books to Scrape.
The scraper automatically navigates through all available pages, extracts information about each book, and stores the collected data in a list of dictionaries.
It also performs basic data analysis, providing statistics about book prices and ratings.

Features

Scrapes all available pages automatically.
Extracts book titles, prices, availability, and ratings.
Uses pagination to navigate through multiple pages.
Stores collected information in a list of dictionaries.
Allows users to choose whether to print all scraped books.

Calculates basic statistics:
    Total number of books.
    Lowest and highest book price.
    Average book price.
    Highest and lowest book rating.

Technologies Used

Python – Main programming language.
Requests – Sending HTTP GET requests to retrieve webpage content.
BeautifulSoup4 – Parsing HTML and extracting information.
urllib.parse (urljoin) – Constructing full URLs when navigating between pages.

What I Learned

Through this project, I practiced and improved my understanding of:
Making HTTP requests using the Requests library.
Parsing HTML with BeautifulSoup.
Working with CSS selectors (select() and select_one()).
Navigating through multiple pages using pagination.
Constructing URLs with urljoin().
Extracting and processing data from HTML elements.
Working with lists and dictionaries to organize collected data.
Performing basic data analysis using Python.

Disclaimer
This project was created for educational purposes using Books to Scrape, a website designed for practicing web scraping.