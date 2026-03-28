import pandas as pd 
import yfinance as yf 

def get_data(stock):
    data = yf.download(stock, start="2023-01-01")
    return data