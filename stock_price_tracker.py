import yfinance as yf
import time

def stock_price_tracker(ticker_symbol, interval=5):
   #Tracks the real-time stock price for the given ticker symbol
   
   stock = yf.Ticker(ticker_symbol)
   
   try:
       while True:
           data = stock.history(period="1d", interval="1m")
           if not data.empty:
               current_p = data['Close'].iloc[-1]#Get the latest closing price
               print(f"{ticker_symbol} Current Price:${current_p:.2f}")
           else:
               print("No data available at the moment.")
           time.sleep(interval)
   except KeyboardInterrupt:
       print("Real-time stock price tracking has stopped.")
       
stock_price_tracker("AAPL", interval=10)