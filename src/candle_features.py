import talib
from set_features import add_feature



def create_candle_features(data,features):
    data["Doji"]=talib.CDLDOJI(
        data["Open"],
        data["Close"],
        data["High"],
        data["Low"],
    )
    features=add_feature(features,"Doji")

    data["Hammer"]=talib.CDLHAMMER(
        data["Open"],
        data["Close"],
        data["High"],
        data["Low"],
    )
    features=add_feature(features,"Hammer")

    data["Hangingman"]=talib.CDLHANGINGMAN(
        data["Open"],
        data["Close"],
        data["High"],
        data["Low"],
    )
    features=add_feature(features,"Hangingman")

    data["Shootingstar"]=talib.CDLSHOOTINGSTAR(
        data["Open"],
        data["Close"],
        data["High"],
        data["Low"],
    )
    features=add_feature(features,"Shootingstar")

    data["InvertedHammer"]=talib.CDLINVERTEDHAMMER(
        data["Open"],
        data["Close"],
        data["High"],
        data["Low"],
    )
    features=add_feature(features,"InvertedHammer")


    #Two candle features Phase 2
    data["Engulfing"]=talib.CDLENGULFING(
        data["Open"],
        data["Close"],
        data["High"],
        data["Low"],
    )
    features=add_feature(features,"Engulfing")

    data["Harami"]=talib.CDLHARAMI(
        data["Open"],
        data["Close"],
        data["High"],
        data["Low"],
    )
    features=add_feature(features,"Harami")

    data["Piercing"]=talib.CDLPIERCING(
        data["Open"],
        data["Close"],
        data["High"],
        data["Low"],
    )
    features=add_feature(features,"Piercing")

    data["DarkCloudCover"]=talib.CDLDARKCLOUDCOVER(
        data["Open"],
        data["Close"],
        data["High"],
        data["Low"],
    )
    features=add_feature(features,"DarkCloudCover")

    #3 Canle feature phase 3
    data["MorningStar"]=talib.CDLMORNINGSTAR(
            data["Open"],
            data["Close"],
            data["High"],
            data["Low"],
        )
    features=add_feature(features,"MorningStar")

    data["EveningStar"]=talib.CDLEVENINGSTAR(
            data["Open"],
            data["Close"],
            data["High"],
            data["Low"],
        )
    features=add_feature(features,"EveningStar")

    data["ThreeWhiteSoldiers"]=talib.CDL3WHITESOLDIERS(
            data["Open"],
            data["Close"],
            data["High"],
            data["Low"],
        )
    features=add_feature(features,"ThreeWhiteSoldiers")





    data["ThreeBlackCrows"]=talib.CDL3BLACKCROWS(
            data["Open"],
            data["Close"],
            data["High"],
            data["Low"],
        )
    features=add_feature(features,"ThreeBlackCrows")

    data["ThreeInside"]=talib.CDL3INSIDE(
            data["Open"],
            data["Close"],
            data["High"],
            data["Low"],
        )
    features=add_feature(features,"ThreeInside")

    
    data["ThreeOutside"]=talib.CDL3OUTSIDE(
            data["Open"],
            data["Close"],
            data["High"],
            data["Low"],
        )
    features=add_feature(features,"ThreeOutside")

    


    


    return data,features