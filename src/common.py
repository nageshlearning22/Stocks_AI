import pandas as  pd 
import requests
from io  import StringIO

def save_results(results,ticker,model_name,accuracy,precision,f1):
    results.append({
        "Stock": ticker,
        "Model":model_name,
        "Accuracy": accuracy,
        "Precision" : precision,
        "F1_Score": f1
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