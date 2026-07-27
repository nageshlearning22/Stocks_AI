import pandas as pd
from common import read_csv_url
def get_sector_indices():

    sector_links = {
        "^CNXAUTO": "https://www.niftyindices.com//IndexConstituent/ind_niftyautolist.csv",
        "^NSEBANK":"https://www.niftyindices.com//IndexConstituent/ind_niftybanklist.csv",
       # "^CNXCEMENT":"https://www.niftyindices.com/IndexConstituent/ind_NiftyCement_list.csv",
        "NIFTY_OIL_AND_GAS.NS":"https://www.niftyindices.com/IndexConstituent/ind_niftyoilgaslist.csv",
         "^CNXPHARMA":"https://www.niftyindices.com/IndexConstituent/ind_niftypharmalist.csv",
         # "NIFTY_POWER":"https://www.niftyindices.com/IndexConstituent/ind_niftyPower_list.csv",
          "^CNXFIN":"https://www.niftyindices.com/IndexConstituent/ind_niftyfinancelist.csv",
       # "^CNXCAPITALGOODS":"https://www.niftyindices.com/IndexConstituent/ind_niftyCapitalGoods_list.csv",
        #"^CNXCHEMICALS":"https://www.niftyindices.com/IndexConstituent/ind_niftyChemicals_list.csv",
        #"^CNXCONSTRUCTION":"https://www.niftyindices.com/IndexConstituent/ind_niftyConstruction_list.csv",
        #"NIFTY_CONSUMER_SERVICES":"https://www.niftyindices.com/IndexConstituent/ind_niftyConsumerServices_list.csv",
        "^CNXFMGC":"https://www.niftyindices.com/IndexConstituent/ind_niftyfmcglist.csv",
        "NIFTY_HEALTHCARE.NS":"https://www.niftyindices.com/IndexConstituent/ind_niftyhealthcarelist.csv",
       # "NIFTY_HOSPITALS":"https://www.niftyindices.com/IndexConstituent/ind_niftyHospitals_list.csv",
       # "NIFTY_HOUSING_FINANCE":"https://www.niftyindices.com/IndexConstituent/ind_niftyHousingFinance_list.csv",
       # "NIFTY_INSURANCE":"https://www.niftyindices.com/IndexConstituent/ind_niftyInsurance_list.csv",
        "^CNXIT":"https://www.niftyindices.com/IndexConstituent/ind_niftyitlist.csv",
        "^CNXMEDIA":"https://www.niftyindices.com/IndexConstituent/ind_niftymedialist.csv",
        "^CNXMETAL":"https://www.niftyindices.com/IndexConstituent/ind_niftymetallist.csv",
       # "NIFTY_NBFC":"https://www.niftyindices.com/IndexConstituent/ind_niftyNBFC_list.csv",
        "NIFTY_PVT_BANK.NS":"https://www.niftyindices.com/IndexConstituent/ind_nifty_privatebanklist.csv",
        "^CNXPSUBANK":"https://www.niftyindices.com/IndexConstituent/ind_niftypsubanklist.csv",
        "^CNXREALTY":"https://www.niftyindices.com/IndexConstituent/ind_niftyrealtylist.csv",
         "NIFTY_RETAIL":"https://www.niftyindices.com/IndexConstituent/ind_niftyRetail_list.csv",
          #"NIFTY_TELECOMMUNICATIONS":"https://www.niftyindices.com/IndexConstituent/ind_niftyTelecommunications_list.csv",
           "NIFTY_CONSR_DURBL.NS":"https://www.niftyindices.com/IndexConstituent/ind_niftyconsumerdurableslist.csv",
          # "NIFTY_500_HealthCare":"https://www.niftyindices.com/IndexConstituent/ind_nifty500Healthcare_list.csv",
           #"NIFTY_MID_SMALL_FINANCES":"https://www.niftyindices.com/IndexConstituent/ind_niftymidsmallfinancailservice_list.csv",
           #"NIFTY_MID_SMALL_HEALTHCARE":"https://www.niftyindices.com/IndexConstituent/ind_niftymidsmallhealthcare_list.csv",
           #"NIFTY_MID_SMALL_TELECOM":"https://www.niftyindices.com/IndexConstituent/ind_niftymidsmallitAndtelecom_list.csv",
           #"NIFTY_20_50_Financial_service":"https://www.niftyindices.com/IndexConstituent/ind_niftyfinancialservices25-50list.csv",
    }
    #print("Total Sectors",sector_links.keys())
    sector_data=[]
    for sector ,url in sector_links.items():
        #print(sector)
        
        df=read_csv_url(url)
        df["Sector_Index"]=sector
        sector_data.append(df)
        sector_df=pd.concat(sector_data,ignore_index=True)

    return sector_df