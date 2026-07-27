

def get__returns_pct(data,n):
    if(n==0):
        returns=data["Close"].pct_change()
    else:
        returns=data["Close"].pct_change(n)
    

    return returns

def get_MA(data,n):
    ma=data["Close"].rolling(window=n).mean()

    return ma

def get_Volatility(data,n):
    vol=data["Close"].rolling(window=n).std()

    return vol

def get_future_close(data,n):
    fc=data["Close"].shift(-n)

    return fc

def get_MA_GAP(data):
    ma_gap=data["Close"]-data["MA_20"]

    return ma_gap

def get_RSI(data):
    delta=data["Close"].diff()
    #Replacing negative gain with 0
    #replacing +ve loss by 0
    gain=delta.clip(lower=0)
    loss=-delta.clip(upper=0)
    avg_gain=gain.rolling(window=14).mean()
    avg_loss=loss.rolling(window=14).mean()
    rs = avg_gain/avg_loss
    rsi=100 - (100/(1 + rs))

    return rsi



def get_return_lag(data,n):
    rl=data["Daily_Return"].shift(n)

    return rl

def get_MACD(data):
    ema12=data["Close"].ewm(span=12,adjust=False).mean()
    ema26=data["Close"].ewm(span=26,adjust=False).mean()
    
    macd=ema12 - ema26

    return macd

def get_Bollinger_Bands(data):
    data["BB_Upper"]=data["MA_20"] + 2 * data["Volatility_20"]
    data["BB_Lower"]=data["MA_20"]  -2 * data["Volatility_20"]
    data["BB_Position"]= ((data["Close"] - data["BB_Lower"])/(data["BB_Upper"]-data["BB_Lower"]))

    return data

def get_TR_Prev_close(data):
    data["Prev_close"]=data["Close"].shift(1)
    data["TR1"]=data["High"]-data["Low"]
    data["TR2"]=abs(data["High"] -data["Prev_close"])
    data["TR3"]=abs(data["Low"]-data["Prev_close"])
    data["TR"]=data[["TR1","TR2","TR3"]].max(axis=1)

    return data

def get_ATR14(data):
    atr14=data["TR"].rolling(window=14).mean()

    return atr14


def get_future_max_close(data,future_days):
    reversed_close=data["Close"][::-1]
    rolling_max_reversed=reversed_close.rolling(window=future_days,min_periods=1).max()
    future_max=rolling_max_reversed[::-1]
    future_max=future_max.shift(-1)
    data["Future_max"]=future_max
    return data