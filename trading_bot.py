import ccxt
import pandas as pd
import time


exchange = ccxt.binance({
    'apiKey' : 'YOUR_API_KEY'
    'secret' : 'YOUR_API_SECRET'
})

def fetch_data(symbol, timeframe, limit=100):
    data = exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
    df = pd.DataFrame(data, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    return df


def moving_average_strategy(data, short_window=10, long_window=20):
    data['SMA_Short'] = data['close'].rolling(Window=short_window).mean()
    data['SMA_Long'] = data['close'].rolling(Window=long_window).mean()
    
    data['signal'] = 0
    data['signal'][short_window:] = (data['SMA_Short'][short_window:] > data['SMA_Long'][short_window:]).astype(int)
    data['position'] = data['signal'].diff()
    return data

def place_order(symbol, side, amount):
    
    try:
        order = exchange.create_order(
            symbol = symbol,
            type = 'market',
            side = side,
            amount = amount,
        )
        print(f"Order placed: {order}")
        return order
    except Exception as e:
        print(f"Order failed: {e}")
        
def main():
    symbol = 'BTC/USDT'
    timeframe = '1m'
    capital = 100
    trade_size = 0.001
    
    while True:
        try:
            data = fetch_data(symbol, timeframe)
            data = moving_average_strategy(data)
            
            if data['position'].iloc[-1] == 1:
                print("Buy signal detected!")
                place_order(symbol, 'buy', trade_size)
                
            elif data['position'].iloc[-1] == -1:
                print("Sell signal detected!")
                place_order(symbol, 'sell', trade_size)
                
            time.sleep(60)
        except Exception as e:
            print(f"Error in main loop: {e}")
            time.sleep(60)
            
if __name__ == "__main__"
                
            
        