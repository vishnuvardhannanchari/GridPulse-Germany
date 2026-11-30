
import pandas as pd
import psycopg2

# Read cleaned data
df = pd.read_csv("data/processed/germany_energy_cleaned.csv")

# Connect to PostgreSQL
conn = psycopg2.connect(
    host="localhost",
    database="gridpulse_germany",
    user="postgres",
    password="Vishnu@123",
    port="5432"
)

cursor = conn.cursor()

# Insert data
insert_query = """
INSERT INTO energy_data (timestamp, value, energy_type)
VALUES (%s, %s, %s)
"""

for _, row in df.iterrows():
    cursor.execute(
        insert_query,
        (
            row["timestamp"],
            row["value"],
            row["energy_type"]
        )
    )

conn.commit()

cursor.close()
conn.close()

print("Energy data successfully loaded into PostgreSQL!")
print("Total rows inserted:", len(df))
