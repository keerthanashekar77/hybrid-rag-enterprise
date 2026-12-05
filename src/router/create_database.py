
import os
import glob
import pandas as pd
import sqlite3

RAW_FOLDER = "structured_data/raw"
DB_PATH = "structured_data/database/olist.db"

os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

connection = sqlite3.connect(DB_PATH)

for file_path in glob.glob(os.path.join(RAW_FOLDER, "*.csv")):
    table_name = os.path.basename(file_path).replace(".csv", "")

    df = pd.read_csv(file_path)
    df.to_sql(
        table_name,
        connection,
        if_exists="replace",
        index=False
    )

    print(f"Imported {table_name}: {len(df)} rows")

connection.close()
print("Database created:", DB_PATH)
