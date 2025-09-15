import requests as r
import bs4
from datetime import datetime
import  time
import schedule

url = 'http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html'
headers = {
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36'
}


def track_prices():
    print(datetime.now())
    try:
        p_response = r.get(url, headers=headers)
        soup = bs4.BeautifulSoup(p_response.text, features='lxml')
        
        price = soup.find('p', class_='price_color')

        
        
        if price:
            final_price = price.text.strip()
            print(f"Product URL: {url}, Price: {final_price}")
        else:
            print(f"Product URL: {url}, Price not found")
    except Exception as e:
        print(f"Error tracking product: {str(e)}")
schedule.every(1).minutes.do(track_prices)

while True:
    schedule.run_pending()
    time.sleep(1)