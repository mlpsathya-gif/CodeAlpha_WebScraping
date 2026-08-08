"""
Web Scraping Project - CodeAlpha Task 1
Scrapes book data from books.toscrape.com
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
from datetime import datetime

print("🚀 Starting Web Scraping...")
print("=" * 50)

def scrape_books():
    """Scrape book data from the website"""
    
    base_url = "https://books.toscrape.com/"
    all_books = []
    page_num = 1
    
    while True:
        # URL for each page
        if page_num == 1:
            url = base_url + "catalogue/page-1.html"
        else:
            url = base_url + f"catalogue/page-{page_num}.html"
        
        print(f"📖 Scraping Page {page_num}...")
        
        # Request the page
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
        except:
            print(f"✅ No more pages found. Total pages scraped: {page_num-1}")
            break
        
        # Parse HTML
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find all books on this page
        books = soup.find_all('article', class_='product_pod')
        
        if not books:
            break
        
        # Extract data from each book
        for book in books:
            # Title
            title = book.h3.a['title']
            
            # Price - Clean special characters
            price_raw = book.find('p', class_='price_color').text
            # Remove Â and £ characters
            price = price_raw.replace('Â', '').replace('£', '')
            
            # Rating
            rating_tag = book.find('p', class_='star-rating')
            rating_classes = rating_tag['class']
            rating_map = {
                'One': 1, 'Two': 2, 'Three': 3, 
                'Four': 4, 'Five': 5
            }
            rating = rating_map.get(rating_classes[1], 0)
            
            # Availability
            availability = book.find('p', class_='instock availability')
            in_stock = availability.text.strip() if availability else "Unknown"
            
            # Book link
            book_link = book.h3.a['href']
            if page_num == 1:
                full_link = base_url + book_link
            else:
                full_link = base_url + "catalogue/" + book_link
            
            all_books.append({
                'Title': title,
                'Price': price,  # Cleaned price
                'Rating': f"{rating} ★",
                'Availability': in_stock,
                'URL': full_link,
                'Scraped_Date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
        
        page_num += 1
        time.sleep(1)
    
    return all_books

def save_to_csv(books_data):
    """Save scraped data to CSV file"""
    
    if not books_data:
        print("❌ No data scraped!")
        return None
    
    df = pd.DataFrame(books_data)
    filename = 'books.csv'
    df.to_csv(filename, index=False, encoding='utf-8')
    
    print(f"\n✅ Data saved to {filename}")
    print(f"📊 Total books scraped: {len(df)}")
    
    return df

def analyze_data(df):
    """Perform basic analysis"""
    
    print("\n" + "=" * 50)
    print("📊 DATA ANALYSIS")
    print("=" * 50)
    
    print("\n📌 First 5 Books:")
    print(df.head())
    
    # Clean price and convert to numeric
    df['Price_Numeric'] = df['Price'].astype(float)
    
    print(f"\n💰 Price Statistics:")
    print(f"   Average Price: £{df['Price_Numeric'].mean():.2f}")
    print(f"   Cheapest: £{df['Price_Numeric'].min():.2f}")
    print(f"   Most Expensive: £{df['Price_Numeric'].max():.2f}")
    
    print(f"\n⭐ Rating Distribution:")
    rating_counts = df['Rating'].value_counts().sort_index()
    for rating, count in rating_counts.items():
        print(f"   {rating}: {count} books")
    
    print(f"\n📦 Availability:")
    print(df['Availability'].value_counts())
    
    return df

# -------------------- MAIN EXECUTION --------------------
if __name__ == "__main__":
    try:
        # Scrape data
        books_data = scrape_books()
        
        # Save to CSV
        df = save_to_csv(books_data)
        
        # Analyze data
        if df is not None:
            df = analyze_data(df)
            
        print("\n" + "=" * 50)
        print("✅ WEB SCRAPING COMPLETED SUCCESSFULLY!")
        print("=" * 50)
        print("\n📝 What to do next:")
        print("1. Check your 'books.csv' file")
        print("2. Upload this code to GitHub")
        print("3. Create a video explaining your project")
        print("4. Submit the project using the submission form")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")