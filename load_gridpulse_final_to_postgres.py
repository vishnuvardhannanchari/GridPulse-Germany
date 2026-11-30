
import pandas as pd
from sqlalchemy import create_engine

# Load dataset
df = pd.read_csv(
    "data/processed/gridpulse_final_dataset.csv"
)

print("Dataset rows:", len(df))

# PostgreSQL connection
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

connection_url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password="Vishnu@123",
    host="localhost",
    port=5432,
    database="gridpulse_germany"
)

engine = create_engine(connection_url)

# Load into PostgreSQL
df.to_sql(
    "gridpulse_energy",
    engine,
    if_exists="replace",
    index=False,
    chunksize=1000
)

print("SUCCESS: Data loaded into PostgreSQL")
print("Table: gridpulse_energy")

engine.dispose()