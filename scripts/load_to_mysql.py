import mysql.connector
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
CSV_PATH = os.path.join(BASE_DIR, "processed_data", "nav_cleaned.csv")

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Soumyasree2927",
    database="mf_project"
)

cursor = conn.cursor()

# Load CSV
df = pd.read_csv(CSV_PATH)

# Insert data
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO nav_data (scheme_code, scheme_name, nav, date)
        VALUES (%s, %s, %s, %s)
    """, (int(row['scheme_code']), row['scheme_name'], float(row['nav']), row['date']))

conn.commit()

print("✅ Data inserted into MySQL")

conn.close()