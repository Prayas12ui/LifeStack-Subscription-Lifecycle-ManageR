import pyodbc
import pandas as pd

# Define the connection string
# We use MYDEVICE because that is your server name
conn_str = (
    r'DRIVER={ODBC Driver 17 for SQL Server};'
    r'SERVER=MYDEVICE;'
    r'DATABASE=LifeStackDB;'
    r'Trusted_Connection=yes;'
)

try:
    # Establish the connection
    conn = pyodbc.connect(conn_str)
    print("Connection Successful! 🚀")

    # Run a simple query to fetch our data
    query = "SELECT * FROM Subscriptions"
    df = pd.read_sql(query, conn)

    # Display the result
    print("\n--- Your Subscriptions ---")
    print(df)

    # Close the connection
    conn.close()

except Exception as e:
    print(f"Error: {e} ❌")