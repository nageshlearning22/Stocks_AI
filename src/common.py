import pandas as  pd 
import requests
from io  import StringIO

def save_results(results,ticker,model_name,accuracy,precision,f1,recall,base_rate,no_positives):
    results.append({
        "Stock": ticker,
        "Model":model_name,
        "Accuracy": accuracy,
        "Precision" : precision,
        "F1_Score": f1,
        "Recall" : recall,
        "Base-rate" : base_rate,
        "No-positives": no_positives
    })

    return results

def read_csv_url(url):
    headers= {
        "User-Agent" : "Mozilla/5.0"
    }

    response=requests.get(url,headers=headers,timeout=20)
    
    df=pd.read_csv(StringIO(response.text))
    return df

def get_Split_Date(data):
    min_date=data.index.min()
    max_date=data.index.max()
    total_days=(max_date-min_date).days
    split_days= 0.8 * total_days
    split_date= min_date +pd.Timedelta(days=split_days)

    return split_date


def get_Split_Dates_3(data):
    min_date=data.index.min()
    max_date=data.index.max()
    total_days=(max_date-min_date).days

    split_days_1= 0.6 * total_days
    split_days_2= 0.8 * total_days

    split_date_1= min_date +pd.Timedelta(days=split_days_1)
    split_date_2= min_date +pd.Timedelta(days=split_days_2)

    return split_date_1,split_date_2