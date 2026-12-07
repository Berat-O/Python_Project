import yfinance as yf
import matplotlib.pyplot as plt

def analyze_stock(ticker):
    print(f"Fetching data for {ticker}...")
    # Get historical data for the last 6 months
    stock_data = yf.download(ticker, period="6mo")
    
    if stock_data.empty:
        print("Invalid ticker or no data found.")
        return

    # Calculate a 20-day moving average
    stock_data['MA20'] = stock_data['Close'].rolling(window=20).mean()
    
    # Plot the data
    plt.figure(figsize=(10, 5))
    plt.plot(stock_data['Close'], label='Closing Price', color='blue')
    plt.plot(stock_data['MA20'], label='20-Day Moving Average', color='orange')
    plt.title(f'{ticker} Stock Analysis (Last 6 Months)')
    plt.xlabel('Date')
    plt.ylabel('Price (USD)')
    plt.legend()
    plt.grid()
    plt.show()

if __name__ == "__main__":
    ticker_symbol = input("Enter a stock ticker symbol (e.g., AAPL, MSFT, TSLA): ")
    analyze_stock(ticker_symbol.upper())
