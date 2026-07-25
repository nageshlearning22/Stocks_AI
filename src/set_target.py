def set_Target(data):

    #test=(data["Future_Close"] > data["Close"])
    target_pct=3
    
    gain_loss=data["Future_Close"]-data["Close"]
    actual_pct= (gain_loss / data["Close"]) * 100
    test=actual_pct > target_pct
    test2=test.astype(int)

    return test2