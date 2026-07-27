from features import get_future_max_close
def set_Target(data):
    data=get_future_max_close(data,40)
    #test=(data["Future_Close"] > data["Close"])
    target_pct=5

    max_gain_pct=((data["Future_max"]-data["Close"])/data["Close"]) *100
    target=(max_gain_pct > target_pct).astype(int)

    gain_loss=data["Future_Close"]-data["Close"]
    actual_pct= (gain_loss / data["Close"]) * 100
    test=actual_pct > target_pct
    test2=test.astype(int)
    #print("targey is :", target.head(2))
    return target