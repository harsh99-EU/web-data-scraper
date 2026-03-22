import requests
from bs4 import BeautifulSoup
import csv

# Target URL (Testing site)
URL = "https://quotes.toscrape.com/"

def scrape_to_csv():
    try:
        response = requests.get(URL)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Extracting quotes and authors
        items = soup.find_all('div', class_='quote')
        
        with open('scraped_data.csv', 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["Quote", "Author"]) # Header
            
            for item in items:
                text = item.find('span', class_='text').text
                author = item.find('small', class_='author').text
                writer.writerow([text, author])
                
        print("Success: Data saved to scraped_data.csv")
    except Exception as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    scrape_to_csv()
