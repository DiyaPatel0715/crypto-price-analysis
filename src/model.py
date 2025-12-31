def get_xy(df):
    X = df[[('Close', 'BTC-USD'), ('Volume', 'BTC-USD'), ('RSI', '')]]
    y = df[('Direction', '')]
    return X, y