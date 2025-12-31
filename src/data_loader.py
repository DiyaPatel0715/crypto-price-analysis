import yfinance as yf #returns multiIndex columns

def load_crypto(symbol="BTC-USD", start="2018-01-01"):
    df = yf.download(symbol, start=start)
    #df.reset_index(inplace=True) changes to single index columns
    return df