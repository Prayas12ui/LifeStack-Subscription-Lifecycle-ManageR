import pandas as pd
import urllib  # This should be on its own line
from sqlalchemy import create_engine

# 1. Create a connection URL for SQLAlchemy
# This is a 'string URI' that Pandas prefers
params = urllib.parse.quote_plus(
    r'DRIVER={ODBC Driver 17 for SQL Server};'
    r'SERVER=MYDEVICE;'
    r'DATABASE=LifeStackDB;'
    r'Trusted_Connection=yes;'
)
conn_str = f"mssql+pyodbc:///?odbc_connect={params}"

# 2. Create the engine
engine = create_engine(conn_str)

try:
    # 3. Use the engine to fetch data
    query = "SELECT * FROM Subscriptions"
    df = pd.read_sql(query, engine)

    # 4. Perform a quick analysis
    total_budget = df['MonthlyCost'].sum()
    
    print("--- 📊 Quick Analytics Report ---")
    print(f"Total Subscriptions: {len(df)}")
    print(f"Total Monthly Spend: ₹{total_budget:.2f}")
    
    # Show only 'Auto-Renew' services
    auto_renew_apps = df[df['IsAutoRenew'] == True]
    print("\n--- ⚠️ Auto-Renewing Services ---")
    print(auto_renew_apps[['ServiceName', 'MonthlyCost']])

except Exception as e:
    print(f"Error: {e}")