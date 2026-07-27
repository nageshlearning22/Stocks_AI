import numpy as np
def create_volume_features(data,features):
    data["Volume_MA20"]= data["Volume"].rolling(window=20).mean()
    data["Volume_Ratio"] = data["Volume"] /data ["Volume_MA20"]

    data["OBV"]=(np.sign(data["Close"].diff())) * data["Volume"].fillna(0).cumsum()
    data["Price_Volume_Divergence"]= data["Close"].pct_change(5) -data["Volume"].pct_change(5)

    data["Volume_Change_5"]= data["Volume"].pct_change(5)
    data["OBV_Change_10"]=data["OBV"].pct_change(10)

    features += ["Volume_MA20",
                 "Volume_Ratio",
                 "Price_Volume_Divergence",
                 "Volume_Change_5",
                 "OBV_Change_10"]


    return data,features 