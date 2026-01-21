import string
import random

url_database = {}

def generate_short_url():
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(6))

def shorten_url():
    long_url = input("Enter long URL: ")
    short_code = generate_short_url()
    url_database[short_code] = long_url
    print("✔ Short URL created:", short_code)

def retrieve_url():
    short_code = input("Enter short URL code: ")
    if short_code in url_database:
        print("Original URL:", url_database[short_code])
    else:
        print("❌ Short URL not found")

def url_shortener():
    while True:
        print("\n----- URL SHORTENER MENU -----")
        print("1. Shorten URL")
        print("2. Retrieve URL")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            shorten_url()
        elif choice == "2":
            retrieve_url()
        elif choice == "3":
            print("Exiting URL Shortener")
            break
        else:
            print("Invalid choice")

url_shortener()
