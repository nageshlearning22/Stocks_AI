import yfinance as yf
from features import get_MA ,get_MA_GAP,get_Volatility,get__returns_pct,get_RSI
from set_features import add_feature

def create_nifty_sector_features(nifty_ticker,data,features):

    keep_columns=["Date","Nifty_Sector_Return_5","Nifty_Sector_Return_20","Nifty_Sector_Volatility_20","Nifty_RSI"]
    """
    if nifty_ticker == "" :
        nifty_ticker="^NSEI"
        """

    

    
    nifty_data=yf.download(nifty_ticker,period="5y",auto_adjust=False)
    nifty_data.columns=nifty_data.columns.get_level_values(0)
    #nifty.columns=nifty.get_level_values(0)
   
   
    if(nifty_data.shape[0]>=300):    
        nifty_data["Nifty_Sector_Return_5"]=get__returns_pct(nifty_data,5)
        features=add_feature(features,"Nifty_Sector_Return_5")
        nifty_data["Nifty_Sector_Return_20"]=get__returns_pct(nifty_data,20)
        features=add_feature(features,"Nifty_Sector_Return_20")
        nifty_data["Nifty_Sector_Volatility_20"]=get_Volatility(nifty_data,20)
        features=add_feature(features,"Nifty_Sector_Volatility_20")
        nifty_data["Nifty_Sector_RSI"]=get_RSI(nifty_data)
        features=add_feature(features,"Nifty_Sector_RSI")
        
        data=data.join(nifty_data[["Nifty_Sector_Return_5","Nifty_Sector_Return_20","Nifty_Sector_Volatility_20","Nifty_Sector_RSI"]],how="left")
    


    return data,features