import os
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# 1. Connect to your new 'behavioral_risk' database in MySQL
password = quote_plus("password")
engine = create_engine(f"mysql+mysqlconnector://root:{password}@localhost/behavioral_risk")

# 2. Point to the folder holding all your unzipped CSVs. 
folder_path = r"C:\Users\jalbi\Documents\Data_Analytics_Portfolio\Case Study Portfolio Projects\Case Study 1_Cyclistic bike-share\03_cleaned_exports"

# 3. Automatically loop through every CSV, create its MySQL table, and load all rows!
for file_name in os.listdir(folder_path):
    if file_name.endswith(".csv"):
        table_name = file_name.replace(".csv", "").lower()
        file_path = os.path.join(folder_path, file_name)
        
        print(f"Loading {file_name} -> table '{table_name}'...")
        df = pd.read_csv(file_path, low_memory=False)
        df.columns = df.columns.str.strip()
        df.to_sql(table_name, con=engine, if_exists="replace", index=False)
        print(f"   Done! ({len(df)} rows loaded)")

print("\nAll CSVs successfully loaded into MySQL 'behavioral_risk'!")
