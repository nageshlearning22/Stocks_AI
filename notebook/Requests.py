

import requests
import pandas as pd 
from io import StringIO

url="https://www.niftyindices.com//IndexConstituent/ind_niftyautolist.csv"
r=requests.get(url,headers={"User-Agent" : "Mozilla/5.0"},timeout=20)

text=r.text
df=pd.read_csv(StringIO(r.text))
print("Hi")
print(df.columns)
#print(r.status_code)
#print(r.url)
#print(r.headers.get("Content-type"))
#print(r.text[:500])