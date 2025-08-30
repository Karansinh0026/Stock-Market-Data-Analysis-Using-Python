import yfinance as yf
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import numpy as np

class StockStack:
    def __init__(self):
        self.items = []
        self.max_size = 5  
    
    def push(self, ticker, data, stock_info):
        for i, item in enumerate(self.items):
            if item[0] == ticker:
                self.items.pop(i)
                break

        if len(self.items) >= self.max_size:
            self.items.pop(0)
        self.items.append((ticker, data, stock_info))
    
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def get_all(self):
        return self.items[::-1]  

def getdata(ticker, days):
    print('Fetching the Data for ', ticker, '...')
    try:
        end_date = datetime.now()
        start_date = end_date - timedelta(days)
        stock = yf.Ticker(ticker)
        data = stock.history(start=start_date, end=end_date)
        data['Short_MA'] = data['Close'].rolling(window=20, min_periods=1).mean()
        data['Long_MA'] = data['Close'].rolling(window=50, min_periods=1).mean()
        if data.empty or data is None:
            print('No Data Found Please Enter a valid Ticker Symbol')
            return None
        return data
    except Exception as e:
        print(f"An error occurred while fetching data:", e)
        return None

def get_Stock_info(ticker):
    try:
        stock = yf.Ticker(ticker)
        Stock_info = stock.info
        return Stock_info
    except Exception as e:
        print(f"An error occurred while fetching stock info:", e)
        return None

def print_Data(ticker, data, Stock_info, stock_stack):
    while True:
        print('-' * 50)
        print('Analysis Options')
        print('-' * 50)
        print('1. Basic Statistics')
        print('2. Graph of Close Price')
        print('3. Graph of Moving Average')
        print('4. Complete Analysis')
        print('5. Graph of Trading Volume')
        print('6. Change Stock')
        print('7. View Recent Stocks')
        print('-' * 50)
        try:
            choice = int(input('Enter your Choice: '))
        except ValueError:
            print("Please enter a valid integer choice.")
            continue

        if choice == 1:
            BasicStatistics(ticker, data, Stock_info)
        elif choice == 2:
            Close_price_graph(ticker, data, Stock_info)
        elif choice == 3:
            Average_graph(ticker, data, Stock_info)
        elif choice == 4:
            Complete_Analysis(ticker, data, Stock_info)
        elif choice == 5:
            Volume_graph(ticker, data, Stock_info)
        elif choice == 6:
            return None
        elif choice == 7:
            recent = stock_stack.get_all()
            if not recent:
                print("No recent stocks analyzed.")
            else:
                print('-' * 50)
                print("Recent Stocks (Most recent first):")
                for i, (t, _, _) in enumerate(recent):
                    print(f"{i+1}. {t}")
                try:
                    sel = int(input("Select a stock number to view (0 to cancel): "))
                    if sel == 0:
                        continue
                    if 1 <= sel <= len(recent):
                        return recent[sel-1]  
                    else:
                        print("Invalid selection")
                except ValueError:
                    print("Please enter a valid number")
        else:
            print('Enter a valid Choice')
    return None

def BasicStatistics(ticker, data, Stock_info):
    if data is None or data.empty:
        print("No data available to plot.")
        return
    print('-' * 50)
    print('Company Name: ', Stock_info['longName'])
    print("Latest Closing Price: ", data["Close"][-1])
    print("52 Week High: ", data["Close"].max())
    print("52 Week Low: ", data["Close"].min())
    print('Average Volume: ', data['Volume'].mean())
    print('Latest Date:', data.index[-1].strftime('%Y-%m-%d'))
    print('-' * 50)

def Close_price_graph(ticker, data, Stock_info):
    if data is None or data.empty:
        print("No data available to plot.")
        return
    plt.figure(figsize=(12, 6))
    plt.plot(data.index, data['Close'], label='Close Price', color='blue')
    plt.title(Stock_info['longName'] + ' Closing Range')
    plt.ylabel('Price($)')
    plt.legend()
    plt.grid(True)
    plt.show()

def Average_graph(ticker, data, Stock_info):
    if data is None or data.empty:
        print("No data available to plot.")
        return
    plt.figure(figsize=(12, 6))
    plt.plot(data.index, data['Short_MA'], label='20-Day MA', color='ORANGE')
    plt.plot(data.index, data['Long_MA'], label='50-Day MA', color='GREEN')
    plt.title(Stock_info['longName'] + ' Moving Average')
    plt.ylabel('Price($)')
    plt.legend()
    plt.grid(True)
    plt.show()

def Complete_Analysis(ticker, data, Stock_info):
    if data is None or data.empty:
        print("No data available to plot.")
        return
    plt.figure(figsize=(12, 6))
    plt.plot(data.index, data['Close'], label='Close Price', color='blue')
    plt.plot(data.index, data['Short_MA'], label='20-Day MA', color='RED')
    plt.plot(data.index, data['Long_MA'], label='50-Day MA', color='GREEN')
    plt.title(Stock_info['longName'] + ' ' + datetime.now().strftime("%Y-%m-%d") + ' Analysis')
    plt.ylabel('Price($)')
    plt.legend()
    plt.grid(True)
    plt.show()

def Volume_graph(ticker, data, Stock_info):
    if data is None or data.empty:
        print("No data available to plot.")
        return
    plt.figure(figsize=(12, 6))
    plt.bar(data.index, data['Volume'], color='gray')
    plt.title(Stock_info['longName'] + ' Trading Volume')
    plt.ylabel('Volume')
    plt.grid(True)
    plt.show()

stock_stack = StockStack()

while True:
    print('=' * 50)
    print('Stock Analysis Tool')
    print('=' * 50)
    print('1. Analyze a Stock')
    print('2. Quit')
    print('=' * 50)
    try:
        choice = int(input("Enter Your Choice: "))
    except ValueError:
        print("Please enter a valid integer choice.")
        continue

    if choice == 1:
        while True:
            print('=' * 50)
            print('Enter Stock Ticker Symbol (e.g., AAPL, MSFT) or "QUIT" to return')
            print('=' * 50)
            ticker = input("Enter your choice: ").upper()
            if not ticker:
                print('Enter a valid Ticker symbol')
            elif ticker == 'QUIT':
                break
            else:
                print('=' * 50)
                print('Enter the number of Days Whose data You Want')
                print('=' * 50)
                try:
                    days = int(input("Enter the No of Days: "))
                except ValueError:
                    print('Enter digit')
                    continue
                data = getdata(ticker, days)
                if data is None:
                    continue
                Stock_info = get_Stock_info(ticker)
                print("Data Fetched Successfully")
                stock_stack.push(ticker, data, Stock_info) 
                
                while True:
                    result = print_Data(ticker, data, Stock_info, stock_stack)
                    if result is None: 
                        break
                    else: 
                        ticker, data, Stock_info = result

    elif choice == 2:
        print("Thanks for Visiting")
        print('=' * 50)
        break
    else:
        print('Enter a valid choice')