def add_rsi(df, window=14):
    close = df[('Close', 'BTC-USD')]
    delta = close.diff()
    gain = delta.where(delta > 0, 0)
    loss = -delta.where(delta < 0, 0)

    avg_gain = gain.rolling(window).mean()
    avg_loss = loss.rolling(window).mean()

    rs = avg_gain / avg_loss
    df[('RSI', '')] = 100 - (100 / (1 + rs))
    return df


def add_direction(df):
    df[('Tomorrow_Close', 'BTC-USD')] = df[('Close', 'BTC-USD')].shift(-1)
    df[('Direction', '')] = (df[('Tomorrow_Close', 'BTC-USD')] > df[('Close', 'BTC-USD')]).astype(int)
    return df