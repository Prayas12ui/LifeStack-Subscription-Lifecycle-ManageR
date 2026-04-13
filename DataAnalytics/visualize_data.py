import pandas as pd
import matplotlib.pyplot as plt
import urllib
from sqlalchemy import create_engine

# 1. Setup Connection
params = urllib.parse.quote_plus(
    r'DRIVER={ODBC Driver 17 for SQL Server};'
    r'SERVER=MYDEVICE;'
    r'DATABASE=LifeStackDB;'
    r'Trusted_Connection=yes;'
)
engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}")

try:
    # 2. Fetch Data
    df = pd.read_sql("SELECT * FROM v_SubscriptionSummary", engine)

    # 3. Aggregate Data for Analytics
    category_data = df.groupby('CategoryName')['MonthlyCost'].sum()

    # 4. Professional Visualization
    plt.style.use('ggplot') # Adds a professional grey grid background
    plt.figure(figsize=(12, 7))

    # Create the pie chart with a "shadow" and "startangle" for a better look
    # autopct adds the percentage labels automatically
    plt.pie(category_data, 
            labels=category_data.index, 
            autopct='%1.1f%%', 
            startangle=140,
            shadow=True,
            colors=['#264653', '#2a9d8f', '#e9c46a', '#f4a261'])

    plt.title('Monthly Subscription Spend by Category', fontsize=15, fontweight='bold')
    
    # Adding a legend makes it look like a formal report dashboard
    plt.legend(title="Categories", loc="center left", bbox_to_anchor=(1, 0, 0.5, 1))

    plt.tight_layout()
    print("Generating professional analytics chart... 🚀")
    plt.show()
except Exception as e:
    print(f"Error: {e} ❌")