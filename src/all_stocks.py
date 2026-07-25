import pandas as pd
from common import read_csv_url
def get_all_stocks():
    all_stocks=[]
    url ="https://nsearchives.nseindia.com/content/equities/EQUITY_L.csv"
    df=read_csv_url(url)
    all_stocks.append(df)
    all_stocks_df=pd.concat(all_stocks,ignore_index=True)

    return all_stocks_df


def all_stock_data_clean(data,nifty_index_df,nifty_sector_stocks):


    data["Yticker"]= data["SYMBOL"] + ".NS"
    data=data.merge(nifty_index_df[["SYMBOL","NIFTY_SYMBOL"]],on="SYMBOL",how="left")
    #print(nifty_sector_stocks.columns)
    data=data.merge(nifty_sector_stocks[["SYMBOL","Sector_Index"]],on="SYMBOL",how="left")
    return data