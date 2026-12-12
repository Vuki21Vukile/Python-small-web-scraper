
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin    #importing modules

current_url = "https://books.toscrape.com"  #base url for a site I'm gonna scrape

books_data = []     #creating and empty list where I can store my book_data dictionary

while current_url: #this is running while the current URL is valid
    request = requests.get(current_url) #sending a get request to my base url
    request.raise_for_status()  #checking the status of the url

    soup = BeautifulSoup(request.content, "html.parser")    #BeautifulSoup turns HTML content into a structure, through which I can easily search for element

    next_page = soup.select_one("li.next a")    #here i "find" the next page

    if next_page:   #if the next page exists I'm going to:
        next_url = next_page["href"]    #"get" its href
        full_url = urljoin(current_url, next_url)    #and with urljoin we create a full url that leads us to our next page
        current_url = full_url
    else:
        current_url = None

    books = soup.select("article.product_pod")  #with .select() i find all the elements that match the selector and return a list
    for book in books: #here I just go through all the books
        title = book.select_one("h3 a")         #select_one() finds the first element that matches the selector
        price = book.select_one("p.price_color")
        stock = book.select_one("p.instock")
        rating = book.select_one("p.star-rating")

        book_data = {   #creating a dictionary where I display all my data (title, price, availability, rating)
            "title": title.text if title else "Not found",
            "price": float(price.text.replace("£", "")) if price else "Not found",  #with these if statements I'm checking if the elements exist
            "availability": stock.text.strip() if stock else "Not found",
            "rating": rating['class'][1] if rating else "Not found"
        }

        books_data.append(book_data)    #and here I append everything into a list a created earlier

printing_choice = input("Do you want to print all the books (y): ").lower() #user choice for printing all the book data, because there is a lot of books
if printing_choice == "y":
    for book in books_data:
        print(book)

print(f"\nTotal number of books: {len(books_data)}")    #printing total number of books

min_price = min(book["price"] for book in books_data)   #lowest price
print(f"Lowest price: {min_price}")

max_price = max(book["price"] for book in books_data)   #highest price
print(f"Highest price: {max_price}")

average_price = sum(book["price"] for book in books_data)/len(books_data)  #average price
print(f"Average price: {round(average_price, 2)}")

highest_rating = max(book["rating"] for book in books_data)  #highest rating
print(f"Highest rating: {highest_rating}")

lowest_rating = min(book["rating"] for book in books_data)  #lowest rating
print(f"Lowest rating: {lowest_rating}")