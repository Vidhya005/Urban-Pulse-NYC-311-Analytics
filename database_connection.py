import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

# MySQL connection
username = "root"
password = "vidhya@2005"

connection_url = URL.create(
    "mysql+pymysql",
    username=username,
    password=password,
    host="localhost",
    port=3306,
    database="urban_pulse"
)

engine = create_engine(connection_url)

print("MySQL connection successful!")

# Load cleaned CSV data
df = pd.read_csv("data/cleaned_data.csv")

# Display total records
print("Total records:", len(df))
print(df.head())

# Import cleaned data into MySQL
df.to_sql(
    name="service_requests",
    con=engine,
    if_exists="append",
    index=False
)

print("Data imported successfully!")